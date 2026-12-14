"""«Держать вход»: продлевать токен входа, пока бот стоит, чтобы следующий запуск и переподключения шли без сайта
и без капчи.

Замер 24.11 (probe_login --fresh --verify, без VPN): токен, продлённый игрой (GetNewAuthTokenCommand), сервер
принимает и на НОВОМ подключении. Значит, пока токен не истёк, войти можно без сайта - и тут же продлить снова.
Продлённый живёт до следующего продления клиента (keyRefreshMs = 3 ч), поэтому продлеваем раньше - через 2 ч.

Здесь только сроки и чтение auth_token.json без самого токена (окну токен не нужен); вход - probe_login --keep-token.
"""
import json
import time

TOKEN_TTL_GAME = 3 * 3600.0    # сколько верим продлённому игрой токену
TOKEN_TTL_SITE = 150.0         # токен сайта (клиент продлевает его через 3 мин)
KEEP_AFTER = 2 * 3600.0        # продлённому столько - пора продлевать снова
KEEP_RETRY = 15 * 60.0         # продление не вышло (сеть) - не чаще, чем раз в столько


def info(path):
    """{login, source, saved_at} сохранённого токена без самого токена; None - файла нет или он битый."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or not data.get("token") or not data.get("login"):
        return None
    return {"login": data["login"], "source": data.get("source") or "site",
            "saved_at": float(data.get("saved_at") or 0)}


def ttl(source):
    return TOKEN_TTL_GAME if source == "game" else TOKEN_TTL_SITE


def expires_at(tok):
    return tok["saved_at"] + ttl(tok["source"]) if tok else 0.0


def alive(tok, now=None):
    return bool(tok) and (now or time.time()) < expires_at(tok)


def due(tok, now=None):
    """Пора продлевать: токен ещё жив, но продлён больше KEEP_AFTER назад."""
    now = now or time.time()
    return alive(tok, now) and tok["source"] == "game" and now - tok["saved_at"] >= KEEP_AFTER


def describe(tok, now=None):
    """Строка для окна: когда продлён и до какого времени годится."""
    now = now or time.time()
    if not tok:
        return "токена нет - следующий вход через сайт"
    if not alive(tok, now):
        return "токен истёк - следующий вход через сайт"
    if tok["source"] != "game":
        return "токен сайта (короткий)"
    return (f"продлён в {time.strftime('%H:%M', time.localtime(tok['saved_at']))}, "
            f"годен до {time.strftime('%H:%M', time.localtime(expires_at(tok)))}")
