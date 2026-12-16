"""Уведомления в Telegram от окна бота (panel.py).

Пользователь сам создаёт бота у @BotFather и вводит его токен в окне; токен хранится через DPAPI
(secret_store, имя TOKEN_NAME), в журнал и в status.json не пишется. Номер чата (chat id) - в общих настройках
окна (panel_settings.json: tg_chat). В сообщениях - номер аккаунта и почта со звёздочками, без паролей и токенов.

Отправка - в отдельном потоке (окно не подвисает), одинаковые сообщения не чаще раза в SAME_GAP.
"""
import json
import os
import ssl
import threading
import time
import urllib.parse
import urllib.request

import app_paths as _app_paths
from ovk import secret_store

TOKEN_NAME = "telegram_token"


def _opener():
    """HTTPS-открывалка с проверкой сертификата по своему cacert.pem (как ovk/advmap.py, ovk/site_auth.py).

    На Android и в собранном exe встроенного в Python хранилища сертификатов нет: urlopen падает с
    CERTIFICATE_VERIFY_FAILED, и уведомления не уходят. Берём cacert.pem рядом с файлами бота.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    ctx = None
    for folder in (_app_paths.base_dir(), here, os.path.dirname(here)):
        path = os.path.join(folder, "cacert.pem")
        if os.path.exists(path):
            ctx = ssl.create_default_context(cafile=path)
            break
    if ctx is None:
        try:
            import certifi
            ctx = ssl.create_default_context(cafile=certifi.where())
        except Exception:
            ctx = ssl.create_default_context()
    return urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
API = "https://api.telegram.org/bot{token}/{method}"
TIMEOUT = 15
SAME_GAP = 600.0          # одинаковый текст - не чаще раза в 10 мин
DEATHS_ALERT = 3          # столько смертей за DEATHS_WINDOW - сообщить
DEATHS_WINDOW = 3600.0

_sent = {}
_lock = threading.Lock()


def token():
    return secret_store.secret(TOKEN_NAME)


def set_token(value):
    secret_store.set_secret(TOKEN_NAME, (value or "").strip())


def _call(tok, method, params=None):
    data = urllib.parse.urlencode(params or {}).encode("utf-8") if params else None
    req = urllib.request.Request(API.format(token=tok, method=method), data=data,
                                 headers={"User-Agent": "ovk-panel"})
    with _opener().open(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def send_now(text, tok=None, chat=None):
    """Отправить сразу (в этом потоке). (ok, ошибка)."""
    tok = tok or token()
    if not tok or not chat:
        return False, "не задан токен бота или номер чата"
    try:
        r = _call(tok, "sendMessage", {"chat_id": chat, "text": text, "disable_web_page_preview": "true"})
        return bool(r.get("ok")), r.get("description")
    except Exception as e:   # сеть, 401 (неверный токен), 400 (неверный чат)
        return False, _safe_error(e, tok)


def _safe_error(e, tok):
    text = str(e)
    return text.replace(tok, "***") if tok else text


def send(text, chat, on_done=None, now=None):
    """Отправить в фоне. Одинаковый текст недавно уже ушёл - не шлём (False)."""
    now = now or time.time()
    with _lock:
        if now - _sent.get(text, 0) < SAME_GAP:
            return False
        _sent[text] = now
        for k in [k for k, t in _sent.items() if now - t > SAME_GAP]:
            _sent.pop(k, None)
    tok = token()

    def work():
        ok, err = send_now(text, tok, chat)
        if on_done:
            on_done(ok, err)
    threading.Thread(target=work, daemon=True).start()
    return True


def find_chat(tok=None):
    """Номер чата из последнего сообщения, которое пользователь написал своему боту. (chat id или None, ошибка)."""
    tok = tok or token()
    if not tok:
        return None, "сначала введите токен бота"
    try:
        r = _call(tok, "getUpdates")
    except Exception as e:
        return None, _safe_error(e, tok)
    if not r.get("ok"):
        return None, r.get("description") or "Telegram отказал"
    for upd in reversed(r.get("result") or []):
        msg = upd.get("message") or upd.get("edited_message") or {}
        chat = (msg.get("chat") or {}).get("id")
        if chat is not None:
            return str(chat), None
    return None, "сообщений нет - напишите своему боту в Telegram любое слово и нажмите ещё раз"


# ---- ВКонтакте (25.11, «информатор как в старом боте»): сообщения от сообщества пользователю в личку ----
# Пользователь сам создаёт сообщество, включает в нём «Сообщения», делает ключ доступа с правом «сообщения
# сообщества» и пишет сообществу любое слово со своей страницы. Ключ - через DPAPI (VK_TOKEN_NAME), номер
# собеседника (peer id) - в общих настройках окна (vk_peer).
VK_TOKEN_NAME = "vk_token"
VK_API = "https://api.vk.com/method/{method}"
VK_VERSION = "5.199"
_vk_sent = {}


def vk_token():
    return secret_store.secret(VK_TOKEN_NAME)


def set_vk_token(value):
    secret_store.set_secret(VK_TOKEN_NAME, (value or "").strip())


def _vk_call(tok, method, params=None):
    data = dict(params or {}, access_token=tok, v=VK_VERSION)
    req = urllib.request.Request(VK_API.format(method=method), data=urllib.parse.urlencode(data).encode("utf-8"),
                                 headers={"User-Agent": "ovk-panel"})
    with _opener().open(req, timeout=TIMEOUT) as r:
        return json.loads(r.read().decode("utf-8"))


def _vk_error(r, tok):
    err = (r or {}).get("error") or {}
    text = f"{err.get('error_msg') or 'ВКонтакте отказал'} (код {err.get('error_code')})"
    hint = {5: "ключ доступа неверный или отозван", 15: "нет доступа - включите «Сообщения» в сообществе",
            27: "нужен ключ сообщества, а не личный", 901: "вы не писали сообществу - напишите ему любое слово",
            917: "нет доступа к беседе"}.get(err.get("error_code"))
    return _safe_error(Exception(text + (f": {hint}" if hint else "")), tok)


def vk_send_now(text, tok=None, peer=None, random_id=None):
    """Отправить сразу (в этом потоке). (ok, ошибка)."""
    tok = tok or vk_token()
    if not tok or not peer:
        return False, "не задан ключ сообщества или номер собеседника"
    try:
        r = _vk_call(tok, "messages.send", {"peer_id": peer, "message": text,
                                             "random_id": random_id if random_id is not None
                                             else int(time.time() * 1000) & 0x7fffffff})
    except Exception as e:   # сеть
        return False, _safe_error(e, tok)
    if "error" in r:
        return False, _vk_error(r, tok)
    return True, None


def vk_send(text, peer, on_done=None, now=None):
    """Отправить во ВКонтакте в фоне; одинаковый текст - не чаще раза в SAME_GAP."""
    now = now or time.time()
    with _lock:
        if now - _vk_sent.get(text, 0) < SAME_GAP:
            return False
        _vk_sent[text] = now
        for k in [k for k, t in _vk_sent.items() if now - t > SAME_GAP]:
            _vk_sent.pop(k, None)
    tok = vk_token()

    def work():
        ok, err = vk_send_now(text, tok, peer)
        if on_done:
            on_done(ok, err)
    threading.Thread(target=work, daemon=True).start()
    return True


def vk_find_peer(tok=None):
    """Номер собеседника - кто последним написал сообществу. (peer id или None, ошибка)."""
    tok = tok or vk_token()
    if not tok:
        return None, "сначала введите ключ сообщества"
    try:
        r = _vk_call(tok, "messages.getConversations", {"count": 20, "filter": "all"})
    except Exception as e:
        return None, _safe_error(e, tok)
    if "error" in r:
        return None, _vk_error(r, tok)
    for item in (r.get("response") or {}).get("items") or []:
        peer = (item.get("conversation") or {}).get("peer") or {}
        if peer.get("type") == "user" and peer.get("id"):
            return str(peer["id"]), None
    return None, "сообщений нет - напишите сообществу любое слово со своей страницы и нажмите ещё раз"


class Deaths:
    """Смерти аккаунта по счётчику «смертей сегодня» (stats.json): DEATHS_ALERT за час - пора сообщить."""

    def __init__(self):
        self.last = None
        self.times = []

    def feed(self, count, now=None):
        now = now or time.time()
        if self.last is not None and count > self.last:
            self.times += [now] * (count - self.last)
        self.last = count
        self.times = [t for t in self.times if now - t < DEATHS_WINDOW]
        if len(self.times) >= DEATHS_ALERT:
            n = len(self.times)
            self.times = []
            return n
        return 0


def daily_due(hour, last_day, now=None):
    """Пора ли дневной сводки: наступил час hour, а сегодня ещё не слали. Возвращает сегодняшнюю дату или None."""
    lt = time.localtime(now or time.time())
    today = time.strftime("%Y-%m-%d", lt)
    return today if lt.tm_hour >= int(hour) and last_day != today else None
