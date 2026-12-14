"""Вход на сайт игры - ровно так, как это делает программа запуска Overkings.exe.

Зачем именно так: сайт пускает бота только если запрос неотличим от запуска игры. Проверено разбором OverBot Local:
там нет ни поля captcha, ни распознавания картинки - есть только точная подделка под программу запуска
(desktop-2.0.11.swf), размеренный темп и свой прокси на аккаунт.

Что копируется из OverBot (сверено по строкам бинарника):
  * User-Agent: AdobeAIR/51.1, ru-RU, сборка 533.19.4;
  * Referer: app:/desktop-2.0.11.swf;
  * дополнительное поле тела swf-version=1481.

POST https://www.overkings.ru/client_auth.php {login, password, swf-version} -> XML с токеном входа и адресом
сервера. Поле captcha шлётся только если сайт всё-таки её попросил (тогда ответ вводит человек) - см. probe_login.py.
Пароль не сохраняется и не пишется в журнал.
"""
import http.cookiejar
import os
import ssl
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import app_paths as _app_paths

HOST = "https://www.overkings.ru"
LOCALE = "ru"
TIMEOUT = 30
# Как OverBot: не представляемся Python, представляемся AIR клиентом игры.
AIR_UA = "Mozilla/5.0 (Windows; U; ru-RU) AppleWebKit/533.19.4 (KHTML, like Gecko) AdobeAIR/51.1"
REFERER = "app:/desktop-2.0.11.swf"
SWF_VERSION = "1481"
MIN_INTERVAL = 15.0   # ALLINBOT_AUTH_MIN_INTERVAL у OverBot - не чаще одного входа на аккаунт за 15 с


def _context():
    """SSL-контекст с проверкой сертификата.

    В собранном exe хранилище корневых сертификатов Windows недоступно (проверка падала на
    CERTIFICATE_VERIFY_FAILED), поэтому проверяем по своему файлу cacert.pem: сначала рядом с exe
    или в папке сборки, затем из certifi, и только в последнюю очередь - системное хранилище.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    for folder in (_app_paths.base_dir(), here, os.path.dirname(here)):
        path = os.path.join(folder, "cacert.pem")
        if os.path.exists(path):
            return ssl.create_default_context(cafile=path)
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def make_opener():
    """Один сеанс сайта на весь вход (cookies): картинка капчи привязана к сеансу, в котором её показали
    (2026-11-10: адрес капчи, открытый в браузере, - «403 Запрещено»)."""
    handler = urllib.request.HTTPSHandler(context=_context())
    op = urllib.request.build_opener(handler, urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    op.addheaders = [("User-Agent", AIR_UA), ("Referer", REFERER),
                     ("Accept", "*/*"), ("Accept-Language", "ru-RU")]
    return op


def fetch_captcha(url, opener, path):
    """Скачать картинку капчи в том же сеансе и сохранить в файл - её смотрит и вводит человек."""
    if url.startswith("http://"):
        url = "https://" + url[len("http://"):]
    data = opener.open(url, timeout=TIMEOUT).read()
    with open(path, "wb") as f:
        f.write(data)
    return path


class AuthError(Exception):
    def __init__(self, code, message="", captcha_url=None):
        super().__init__(message or code)
        self.code, self.captcha_url = code, captcha_url


class GameSession:
    """Что программа запуска передаёт клиенту игры (AppView): логин, токен, адрес игрового сервера."""

    def __init__(self, login, token, timestamp, host, port, server_id, extra):
        self.login, self.token, self.timestamp = login, token, timestamp
        self.host, self.port, self.server_id = host, int(port), int(server_id or 0)
        self.extra = extra   # остальные поля ответа сайта (адреса ресурсов и т.п.)

    def __repr__(self):   # токен в журнал не попадает
        return f"GameSession(host={self.host}:{self.port}, server={self.server_id})"


def _text(root, path):
    el = root.find(path)
    return el.text.strip() if el is not None and el.text else ""


def site_login(login, password, captcha=None, opener=None):
    """Вход на сайт. GameSession или AuthError (code: ACCOUNT_BAD_LOGIN_OR_PASSWORD, CAPTCHA_INCORRECT, ...)."""
    fields = {"login": login, "password": password, "swf-version": SWF_VERSION}
    if captcha:
        fields["captcha"] = captcha
    req = urllib.request.Request(HOST + "/client_auth.php", data=urllib.parse.urlencode(fields).encode("utf-8"),
                                 method="POST", headers={"Content-Type": "application/x-www-form-urlencoded"})
    raw = (opener or urllib.request.build_opener()).open(req, timeout=TIMEOUT).read()
    root = ET.fromstring(raw)
    if root.tag == "error-reply":
        code = _text(root, "code") or "UNKNOWN"
        raise AuthError(code, _text(root, "message"), _text(root, "captcha") or None)
    token = _text(root, "auth-token")
    if not token:
        raise AuthError("NO_TOKEN", f"в ответе сайта нет токена (корень <{root.tag}>)")
    extra = {child.tag: (child.text or "").strip() for child in root if len(child) == 0}
    return GameSession(login, token, _text(root, "auth-token-timestamp"), _text(root, "usernode/host"),
                       _text(root, "usernode/port") or 0, _text(root, "usernode/server-id"), extra)
