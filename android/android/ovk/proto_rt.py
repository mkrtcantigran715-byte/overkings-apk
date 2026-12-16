"""Основа протокола игры: примитивы чтения и записи, как в lmbrd.zn.serial.ExtByteArray / StaticSerial клиента.

Числа int - zigzag + varint (writeInt/readInt), long - флаг «большое» + double или int, строка - 2 байта длины + UTF-8.
Тело сообщения в сети сдвинуто побайтно (TcpConnector.inPlace / inPlace2), перед ним - 4 байта длины (big-endian).
"""
import math
import struct

PRIMITIVES_COUNT = 20
INT_MAX, INT_MIN = 2147483647, -2147483648


class Arr(list):
    """Массив AS3: запись по индексу за концом удлиняет его."""
    def __setitem__(self, i, v):
        while len(self) <= i:
            self.append(None)
        list.__setitem__(self, i, v)


def enum_(name, value):
    return f"{name}#{value}"


def eid(v):
    """Номер значения перечисления для записи: 5, "Name#5" или {"id": 5}."""
    if isinstance(v, dict):
        return int(v["id"])
    if isinstance(v, str):
        return int(v.rsplit("#", 1)[-1])
    return int(v)


def prim(code, value):
    """Примитив с явным кодом типа для write (2/12 int, 6/16 long, 5/15 double, 7 строка)."""
    return {"_prim": int(code), "v": value}


def isnan_(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def shift(body):
    """TcpConnector.inPlace (игра -> сервер): байт[i] + (82 + длина/2 + i)."""
    n = len(body)
    return bytes((x + 82 + n // 2 + i) & 0xFF for i, x in enumerate(body))


def unshift(body):
    """TcpConnector.inPlace2 (сервер -> игра): байт[i] - (82 + длина/2 + i)."""
    n = len(body)
    return bytes((x - (82 + n // 2 + i)) & 0xFF for i, x in enumerate(body))


class Reader:
    def __init__(self, data):
        self.d, self.p = data, 0

    def _take(self, n):
        if self.p + n > len(self.d):
            raise EOFError("конец сообщения")
        v = self.d[self.p:self.p + n]
        self.p += n
        return v

    def readByte(self):
        return struct.unpack(">b", self._take(1))[0]

    def readBoolean(self):
        return self._take(1)[0] != 0

    def readRawVarint32(self):
        result, sh = 0, 0
        while True:
            x = self._take(1)[0]
            result |= (x & 0x7F) << sh
            if x < 0x80:
                break
            sh += 7
            if sh > 63:
                raise ValueError("varint")
        return result & 0xFFFFFFFF

    def readInt(self):
        v = self.readRawVarint32()
        r = (v >> 1) ^ -(v & 1)
        return r - (1 << 32) if r > INT_MAX else r

    def readLong(self):
        return self.readDouble() if self.readBoolean() else self.readInt()

    def readShort(self):
        return struct.unpack(">h", self._take(2))[0]

    def readFloat(self):
        return struct.unpack(">f", self._take(4))[0]

    def readDouble(self):
        return struct.unpack(">d", self._take(8))[0]

    def readString(self):
        n = struct.unpack(">H", self._take(2))[0]
        return self._take(n).decode("utf-8", "replace")

    readUTF = readString

    def readBytes(self, n):
        return self._take(n)


class Writer:
    def __init__(self):
        self.d = bytearray()

    def writeByte(self, v):
        self.d.append(int(v) & 0xFF)

    def writeBoolean(self, v):
        self.d.append(1 if v else 0)

    def writeRawVarint32(self, v):
        v &= 0xFFFFFFFF
        while v & ~0x7F:
            self.d.append((v & 0x7F) | 0x80)
            v >>= 7
        self.d.append(v)

    def writeInt(self, v):
        v = int(v or 0)
        v = ((v + (1 << 31)) % (1 << 32)) - (1 << 31)   # к 32 битам со знаком, как int AS3
        self.writeRawVarint32(((v << 1) ^ (v >> 31)) & 0xFFFFFFFF)

    def writeLong(self, v):
        v = 0 if isnan_(v) else v
        big = v > INT_MAX or v < INT_MIN
        self.writeBoolean(big)
        if big:
            self.writeDouble(float(v))
        else:
            self.writeInt(int(v))

    def writeShort(self, v):
        self.d += struct.pack(">h", int(v))

    def writeFloat(self, v):
        self.d += struct.pack(">f", float(v))

    def writeDouble(self, v):
        self.d += struct.pack(">d", float(v))

    def writeString(self, s):
        raw = str(s).encode("utf-8")
        self.d += struct.pack(">H", len(raw)) + raw

    writeUTF = writeString

    def writeBytes(self, b):
        self.d += bytes(b)


class BaseSerial:
    OPCODES = {}        # код типа -> (имя класса, функция чтения, функция записи)
    CODE_BY_NAME = {}   # имя класса -> код типа

    # ---- чтение ----
    def read(self, b):
        return self.read_without_opcode(b, b.readInt())

    def read_without_opcode(self, b, code):
        if code < PRIMITIVES_COUNT:
            return self.read_primitive(code, b)
        entry = self.OPCODES.get(code)
        if not entry or not entry[1]:
            raise ValueError(f"неизвестный код типа {code}")
        return getattr(self, entry[1])({"_t": entry[0]}, b)

    def read_primitive(self, code, b):
        if code in (1, 11):
            return b.readByte() == 1
        if code in (2, 12):
            return b.readInt()
        if code in (3, 13):
            return b.readByte()
        if code in (4, 14):
            return b.readShort()
        if code in (8, 19):
            return b.readFloat()
        if code in (5, 15):
            return b.readDouble()
        if code in (6, 16):
            return b.readLong()
        if code == 7:
            return b.readString()
        if code == 17:
            return self.readList(b)
        if code == -13:
            return self.readByteArray(b)
        if code == -6:
            return self.readLongList(b)
        if code == 18:
            return None
        if code < 0:
            n = b.readInt()
            return [self.read_without_opcode(b, -code) for _ in range(n)]
        raise ValueError(f"неизвестный примитив {code}")

    def readList(self, b):
        n = b.readInt()
        out = []
        if n < 16:
            mask = b.readInt()
            for i in range(n):
                out.append(self.read(b) if mask & (1 << i) else None)
        else:
            for i in range(n):
                out.append(self.read(b) if b.readByte() != 0 else None)
        return out

    def readMap(self, b):
        n = b.readInt()
        return {repr(self.read(b)): self.read(b) for _ in range(n)}

    def readByteArray(self, b):
        n = b.readInt()
        return b.readBytes(n) if n > 0 else b""

    def readLongList(self, b):
        return [b.readLong() for _ in range(b.readInt())]

    # ---- запись ----
    def write(self, o, b):
        """Объект (dict с "_t" - имя класса игры) или примитив -> код типа + поля.
        prim(код, значение) - примитив с заданным кодом (TransportList.push(код, x) клиента: B2C-вызовы,
        где int - код 12, long - 16; без этого int Python уходит как long с кодом 6)."""
        if isinstance(o, dict) and "_prim" in o:
            code, v = int(o["_prim"]), o.get("v")
            b.writeInt(code)
            if code in (1, 11):
                b.writeByte(1 if v else 0)
            elif code in (2, 12):
                b.writeInt(int(v))
            elif code in (3, 13):
                b.writeByte(int(v))
            elif code in (4, 14):
                b.writeShort(int(v))
            elif code in (5, 15):
                b.writeDouble(float(v))
            elif code in (6, 16):
                b.writeLong(int(v))
            elif code in (8, 19):
                b.writeFloat(float(v))
            elif code == 7:
                b.writeString(str(v))
            else:
                raise ValueError(f"не умею примитив с кодом {code}")
            return
        if isinstance(o, dict) and "_t" in o:
            code = self.CODE_BY_NAME.get(o["_t"])
            if code is None:
                raise ValueError(f"неизвестный тип {o['_t']}")
            b.writeInt(code)
            getattr(self, self.OPCODES[code][2])(o, b)
            return
        if o is None:
            b.writeInt(18)
        elif isinstance(o, bool):
            b.writeInt(1)
            b.writeByte(1 if o else 0)
        elif isinstance(o, int):
            b.writeInt(6)
            b.writeLong(o)
        elif isinstance(o, float):
            b.writeInt(5)
            b.writeDouble(o)
        elif isinstance(o, str):
            b.writeInt(7)
            b.writeString(o)
        elif isinstance(o, (bytes, bytearray)):
            b.writeInt(-13)
            self.writeByteArray(o, b)
        elif isinstance(o, list):
            b.writeInt(17)
            self.writeList(o, b)
        else:
            raise ValueError(f"не умею записать {type(o).__name__}")

    def writeList(self, lst, b):
        n = len(lst)
        b.writeInt(n)
        if n < 16:
            mask = 0
            for i, v in enumerate(lst):
                if v is not None:
                    mask |= 1 << i
            b.writeInt(mask)
            for v in lst:
                if v is not None:
                    self.write(v, b)
        else:
            for v in lst:
                b.writeByte(0 if v is None else 1)
                if v is not None:
                    self.write(v, b)

    def writeMap(self, m, b):
        b.writeInt(len(m))
        for k, v in m.items():
            self.write(k, b)
            self.write(v, b)

    def writeByteArray(self, data, b):
        b.writeInt(len(data))
        b.writeBytes(data)

    # ---- сообщение целиком ----
    def decode(self, body):
        """Тело сообщения из сети (со сдвигом) -> (объект, сколько байт не прочитано)."""
        r = Reader(unshift(body))
        obj = self.read(r)
        return obj, len(r.d) - r.p

    def encode(self, obj):
        """Объект -> тело сообщения для сети (со сдвигом, без 4 байт длины)."""
        w = Writer()
        self.write(obj, w)
        return shift(bytes(w.d))
