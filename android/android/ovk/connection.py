"""Подключение к игровому серверу - как TcpConnector клиента: TCP, сообщение = 4 байта длины (big-endian) + тело
со сдвигом. Рукопожатия нет. Команде (SequencedPacket) перед отправкой ставится порядковый номер seqId с 1,
ответ сервера приходит с тем же номером."""
import socket
import struct
import time

from . import ok_proto

SEND_TIMEOUT = 5.0


class Connection:
    def __init__(self, host, port, timeout=30.0, log=print):
        self.serial = ok_proto.Serial()
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(1.0)
        self.buf = b""
        self.next_seq = 1
        self.last_raw = b""   # тело последнего сообщения - для разбора сбоев
        self.log = log
        self.last_send = self.last_recv = time.monotonic()   # для keepalive и поиска «тихо умершей» связи

    def send(self, obj):
        """Отправить объект (dict с "_t"). Номер seqId - как TcpConnector.send.
        Сетевой сбой - ConnectionError (как обрыв при чтении), чтобы цикл бота ушёл на переподключение."""
        obj = dict(obj)
        obj["seqId"] = seq = self.next_seq
        self.next_seq += 1
        body = self.serial.encode(obj)
        try:
            self.sock.settimeout(SEND_TIMEOUT)     # recv мог оставить таймаут в миллисекунды
            self.sock.sendall(struct.pack(">I", len(body)) + body)
        except OSError as e:
            raise ConnectionError(f"отправка не прошла: {e}") from e
        self.last_send = time.monotonic()
        return seq

    def idle(self):
        """Сколько секунд ничего не отправляли."""
        return time.monotonic() - self.last_send

    def silent(self):
        """Сколько секунд сервер ничего не присылал."""
        return time.monotonic() - self.last_recv

    def recv(self, wait=1.0):
        """Следующее сообщение сервера или None (за wait секунд ничего не пришло).

        Ждём сокет ровно оставшееся время: раньше у сокета стоял постоянный таймаут 1 с, и recv(0.03) на молчащем
        узле висел целую секунду - в бою основной узел молчит, и цикл бота ходил раз в секунду вместо ~10 раз."""
        end = time.monotonic() + wait
        while True:
            if len(self.buf) >= 4:
                n = struct.unpack(">I", self.buf[:4])[0]
                if len(self.buf) >= 4 + n:
                    body, self.buf = self.buf[4:4 + n], self.buf[4 + n:]
                    self.last_raw = body
                    try:
                        obj, _rest = self.serial.decode(body)
                    except Exception as e:   # тип, который ещё не разбираем, - не повод рвать связь
                        obj = {"_t": "?", "error": str(e)[:120], "size": n}
                    return obj
            left = end - time.monotonic()
            if left <= 0:
                return None
            try:
                self.sock.settimeout(max(0.001, min(1.0, left)))
                chunk = self.sock.recv(65536)
            except socket.timeout:
                continue
            except ConnectionError:
                raise
            except OSError as e:
                raise ConnectionError(f"сетевой сбой: {e}") from e
            if not chunk:
                raise ConnectionError("сервер закрыл соединение")
            self.last_recv = time.monotonic()
            self.buf += chunk

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass
