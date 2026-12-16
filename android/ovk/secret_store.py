"""Запоминание учётных данных аккаунта: логин открыто, пароль - через DPAPI Windows.

DPAPI (CryptProtectData) шифрует данные ключом текущего пользователя Windows: файл можно читать глазами,
но пароль в нём не лежит открытым текстом, и на другом компьютере он не расшифруется (тогда спросим заново).
Вне Windows - просто base64, чтобы код работал везде.
"""
import base64
import ctypes
import json
import os

try:                        # ctypes.wintypes на Linux/Android не импортируется (нет части типов Windows)
    import ctypes.wintypes as w
    _DWORD = w.DWORD
except Exception:           # noqa: BLE001 - вне Windows DPAPI не нужен, хватает base64
    _DWORD = ctypes.c_ulong

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником
import sys
import time

from . import filelock

FILE = os.path.join(_app_paths.base_dir(), "accounts.json")


class _Blob(ctypes.Structure):
    _fields_ = [("cbData", _DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]


def _blob(data):
    buf = ctypes.create_string_buffer(data, len(data))
    return _Blob(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))


def _take(blob):
    try:
        return ctypes.string_at(blob.pbData, blob.cbData)
    finally:
        ctypes.windll.kernel32.LocalFree(blob.pbData)


def _protect(data):
    if sys.platform != "win32":
        return b"b64:" + base64.b64encode(data)
    out = _Blob()
    ok = ctypes.windll.crypt32.CryptProtectData(ctypes.byref(_blob(data)), None, None, None, None, 0x1,
                                                ctypes.byref(out))
    if not ok:
        raise OSError("CryptProtectData не сработал")
    return b"dpapi:" + _take(out)


def _unprotect(data):
    if data.startswith(b"b64:"):
        return base64.b64decode(data[4:])
    if not data.startswith(b"dpapi:"):
        return data
    out = _Blob()
    ok = ctypes.windll.crypt32.CryptUnprotectData(ctypes.byref(_blob(data[6:])), None, None, None, None, 0x1,
                                                  ctypes.byref(out))
    if not ok:
        raise OSError("CryptUnprotectData не сработал")
    return _take(out)


def _read():
    try:
        with open(FILE, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    data.setdefault("accounts", {})
    return data


def _write(data):
    tmp = f"{FILE}.{os.getpid()}.tmp"   # файл общий для всех аккаунтов (окна и боты пишут его одновременно)
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    for i in range(6):                  # окно в этот миг читает файл - Windows может не дать заменить
        try:
            os.replace(tmp, FILE)
            return
        except PermissionError:
            if i == 5:
                raise
            time.sleep(0.01)


def _change(fn):
    """Прочитать - изменить - записать accounts.json под замком: 5 ботов не затирают записи друг друга."""
    with filelock.locked(FILE):
        data = _read()
        result = fn(data)
        _write(data)
    return result


def last_login():
    """Последний использованный логин - его предлагаем по умолчанию."""
    return _read().get("last") or ""


def remember(login, password=None):
    """Запомнить логин и (если дан) пароль."""
    def apply(data):
        data["last"] = login
        rec = data["accounts"].setdefault(login, {})
        if password:
            try:
                rec["password"] = base64.b64encode(_protect(password.encode("utf-8"))).decode("ascii")
                rec["saved_at"] = time.time()
            except OSError:
                rec["password"] = base64.b64encode(b"b64:" + password.encode("utf-8")).decode("ascii")
    _change(apply)


def password(login):
    """Пароль из хранилища или None (нет записи, другой компьютер, сбой расшифровки)."""
    rec = _read()["accounts"].get(login) or {}
    enc = rec.get("password")
    if not enc:
        return None
    try:
        return _unprotect(base64.b64decode(enc.encode("ascii"))).decode("utf-8")
    except (OSError, ValueError, UnicodeDecodeError, base64.binascii.Error):
        return None


def has_password(login):
    """Пароль записан (без расшифровки - для окна)."""
    return bool(((_read()["accounts"].get(login) or {}).get("password")))


def set_secret(name, value):
    """Прочий секрет (токен Telegram-бота и т.п.) - так же через DPAPI, в accounts.json["secrets"]. Пусто - стереть."""
    def apply(data):
        secrets = data.setdefault("secrets", {})
        if value:
            try:
                secrets[name] = base64.b64encode(_protect(value.encode("utf-8"))).decode("ascii")
            except OSError:
                secrets[name] = base64.b64encode(b"b64:" + value.encode("utf-8")).decode("ascii")
        else:
            secrets.pop(name, None)
    _change(apply)


def secret(name):
    enc = (_read().get("secrets") or {}).get(name)
    if not enc:
        return None
    try:
        return _unprotect(base64.b64decode(enc.encode("ascii"))).decode("utf-8")
    except (OSError, ValueError, UnicodeDecodeError, base64.binascii.Error):
        return None


def chars(login):
    """Персонажи аккаунта, которые бот видел при входе."""
    return [str(c) for c in ((_read()["accounts"].get(login) or {}).get("chars") or [])]


def logins():
    """Все запомненные логины."""
    return sorted(_read()["accounts"], key=str.casefold)


def set_chars(login, names):
    """Запомнить имена персонажей аккаунта (из LoginReply) - чтобы --char находил аккаунт сам."""
    def apply(data):
        rec = data["accounts"].setdefault(login, {})
        rec["chars"] = sorted({str(n) for n in names if n})
    _change(apply)


def login_for_char(name):
    """Аккаунт с персонажем name: тот, где он записан; иначе единственный, чьи персонажи ещё не известны
    (а у остальных такого нет). None - не определить."""
    want = str(name or "").strip().casefold()
    if not want:
        return None
    accounts = _read()["accounts"]
    known = [lg for lg, rec in accounts.items() if any(str(c).casefold() == want for c in rec.get("chars") or [])]
    if known:
        return known[0]
    unknown = [lg for lg, rec in accounts.items() if not rec.get("chars")]
    return unknown[0] if len(unknown) == 1 else None


def world_login_at(login):
    """Когда был последний успешный вход в игру (аренда аккаунта у сервера), 0 - не было."""
    rec = _read()["accounts"].get(login) or {}
    try:
        return float(rec.get("world_login_at") or 0)
    except (TypeError, ValueError):
        return 0.0


def set_world_login(login, when=None, in_world=False, in_service=False):
    """Отметить успешный вход (или последнюю активность). in_world - дошли до региона, тогда аренда считается
    дольше; in_service - ушли, пока персонаж на поле боя (аренда ещё дольше, см. LEASE_TTL_SERVICE)."""
    def apply(data):
        rec = data.setdefault("accounts", {}).setdefault(login, {})
        rec["world_login_at"] = float(when or time.time())
        rec["in_world"] = bool(in_world)
        rec["in_service"] = bool(in_service)
    _change(apply)


def in_service(login):
    """Последний сеанс кончился, когда персонаж был на поле боя."""
    return bool((_read()["accounts"].get(login) or {}).get("in_service"))


def world_login_info(login):
    """(когда был вход, был ли мир)."""
    rec = _read()["accounts"].get(login) or {}
    try:
        return float(rec.get("world_login_at") or 0), bool(rec.get("in_world"))
    except (TypeError, ValueError):
        return 0.0, False


def forget(login=None):
    """Забыть пароль аккаунта (без логина - все пароли). Логин остаётся как последний."""
    def apply(data):
        if login is None:
            for rec in data["accounts"].values():
                rec.pop("password", None)
                rec.pop("saved_at", None)
        else:
            rec = data["accounts"].get(login)
            if rec:
                rec.pop("password", None)
                rec.pop("saved_at", None)
    _change(apply)
