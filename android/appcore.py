"""Ядро окна Overkings для Android: пути, настройки аккаунта, аргументы бота, status.json, журнал,
капча, accounts.json. Без Kivy - тот же код проверяется обычным Python (check_appcore.py) и на ПК.

Контракт файлов - как у panel.py и probe_login.py, менять его нельзя (иначе окно и бот не поймут друг друга):

    BASE/panel_settings.json          настройки аккаунта 1 = общие правила (item_rules)
    BASE/slots/N/panel_settings.json  настройки аккаунта N (N = 2..5)
    BASE/slots/N/status.json          пишет бот, окно читает
    BASE/slots/N/stop.flag            окно создаёт - бот мягко останавливается
    BASE/slots/N/captcha_answer.txt   окно пишет ответ капчи
    BASE/slots/N/probe_log.txt        журнал бота (бот пишет и в stdout - там же)
    BASE/accounts.json                логины и пароли (ovk/secret_store, вне Windows - base64)

BASE на Android - внутренняя папка приложения (ANDROID_PRIVATE, см. app_paths.base_dir()).
"""
import json
import os
import sys
import time

import app_paths

MAX_SLOTS = 5
TABS = ("Сводка", "Фарм", "Бой", "Герой", "Локации", "Постфарм", "Аккаунт")
START_TAB = "Фарм"

BASE = app_paths.base_dir()
RULES = os.path.join(BASE, "panel_settings.json")   # общие для всех аккаунтов поля (item_rules)
SHARED_KEYS = ("item_rules",)
OWN_KEYS = ("char", "login")

SKIP_TOGGLES = (("stun", "Станящие"), ("slow", "Замедляющие"), ("knockback", "Отбрасывающие"),
                ("hex", "Хексящие"), ("disorient", "Дезориентирующие"), ("epic", "Эпические"))
SKIP_DEFAULT = {"epic"}
REGION_NAMES = {3: "Конхобар", 4: "Метанойя", 5: "Панфобион", 10: "Сориан", 11: "Ортре", 12: "Альмерик",
                13: "Вергеланд", 14: "Харангерфьорд", 15: "Хеймскрингла"}
REGION_LIST = sorted(REGION_NAMES.items(), key=lambda kv: kv[0])
POST_TOGGLES = (("vip", "VIP-сундуки"), ("crystals", "Тёмный эфир"), ("sell", "Продавать в магазин"),
                ("bank", "Складывать в банк"), ("frags", "Разбирать «Фрагменты»"),
                ("destroy", "Удалять непродаваемое снаряжение"))
POST_DEFAULT = ("vip", "crystals", "sell", "bank")     # как у окна: выключены только frags и destroy
DIFFICULTY_OPTIONS = (("NORMAL", "Обычная"), ("LEGENDARY", "Легендарная"), ("FABLED", "Мифическая"),
                      ("GODLIKE", "Божественная"))
DUNGEON_MODES = (("all", "Все по очереди"), ("bosses", "Только с боссами"), ("nearest", "Ближайший"))
FIGHT_TOGGLES = (("run_zigzag", "Бежать зигзагом"), ("kill_all_at_end", "Собрать всех и убить"))
VIEWS = ("Журнал", "Добыча за сессию", "Инвентарь")
NONE = "—"

LOG_TAIL = 20000          # байт журнала показываем (последние записи)
BOT_ALIVE_GAP = 15.0      # с: status.json моложе - бот считается живым (как в panel.py)


# ---- пути ----
def slot_dir(slot, create=True):
    """Папка аккаунта: 1 - сама папка приложения, 2..5 - BASE/slots/N (ovk/slots.py)."""
    slot = max(1, min(MAX_SLOTS, int(slot or 1)))
    if slot <= 1:
        return BASE
    path = os.path.join(BASE, "slots", str(slot))
    if create:
        try:
            os.makedirs(path, exist_ok=True)
        except OSError:
            pass
    return path


def slot_path(slot, name, create=True):
    return os.path.join(slot_dir(slot, create), name)


# ---- JSON (как panel._json_file: не разбирать одно и то же дважды в секунду) ----
_CACHE = {}


def read_json(path, failed=None):
    try:
        st = os.stat(path)
        key = (st.st_mtime_ns, st.st_size)
    except FileNotFoundError:
        return {} if failed is None else failed
    except OSError:
        key = None
    got = _CACHE.get(path)
    if key is not None and got is not None and got[0] == key:
        return dict(got[1])
    for i in range(3):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return {} if failed is None else failed
        except (OSError, ValueError):
            if got is not None:
                return dict(got[1])
            if i < 2:
                time.sleep(0.02)
            continue
        data = data if isinstance(data, dict) else {}
        if key is not None:
            _CACHE[path] = (key, data)
        return dict(data)
    return {} if failed is None else failed


def write_json(path, data):
    """Записать JSON целиком (tmp + os.replace): окно не прочитает половину файла."""
    folder = os.path.dirname(path)
    if folder:
        try:
            os.makedirs(folder, exist_ok=True)
        except OSError:
            pass
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    for i in range(6):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if i == 5:
                raise
            time.sleep(0.02)


# ---- настройки аккаунта (panel_settings.json) ----
def load_settings(slot=1):
    """Настройки аккаунта; правила предметов (item_rules) - общие, из panel_settings.json слота 1."""
    data = read_json(slot_path(slot, "panel_settings.json", create=False))
    if int(slot or 1) > 1:
        shared = read_json(RULES, failed=False) or {}
        for key in SHARED_KEYS:
            data.pop(key, None)
            if key in shared:
                data[key] = shared[key]
    return data


def save_settings(slot=1, **values):
    shared = {k: values.pop(k) for k in list(values) if k in SHARED_KEYS and int(slot or 1) > 1}
    if shared:
        merged = read_json(RULES, failed=False) or {}
        merged.update(shared)
        write_json(RULES, merged)
    if values:
        path = slot_path(slot, "panel_settings.json")
        merged = read_json(path, failed=False) or {}
        merged.update(values)
        write_json(path, merged)


def seed_settings(slot=1):
    """Новый аккаунт 2..5 впервые: настройки - копия первого, кроме логина, персонажа и общих правил."""
    if int(slot or 1) <= 1:
        return
    path = slot_path(slot, "panel_settings.json")
    if os.path.exists(path):
        return
    data = read_json(RULES, failed=False)
    data = {k: v for k, v in (data or {}).items() if k not in OWN_KEYS and k not in SHARED_KEYS}
    try:
        write_json(path, data)
    except OSError:
        pass


def post_selected(s):
    """Включённые стадии постфарма: нет сохранённого - как у окна (vip, crystals, sell, bank - без frags/destroy)."""
    post = s.get("post")
    if not isinstance(post, list):
        return list(POST_DEFAULT)
    return [k for k, _text in POST_TOGGLES if k in post]


def skip_selected(s):
    skip = s.get("skip")
    return set(skip if isinstance(skip, list) else SKIP_DEFAULT)


def regions_selected(s):
    out = []
    for raw in s.get("regions") or []:
        try:
            n = int(raw)
        except (TypeError, ValueError):
            continue
        if n in REGION_NAMES:
            out.append(n)
    return out


def difficulty_code(s):
    code = str(s.get("difficulty") or "NORMAL").upper()
    return code if code in dict(DIFFICULTY_OPTIONS) else "NORMAL"


def build_args(s, slot=1):
    """Ключи бота для запуска - точно как panel.py start(): probe_login.py --no-prompt <эти ключи>.

    --world=0: без лимита времени, до кнопки СТОП. Без персонажа (первый вход) бот берёт первого.
    """
    args = [f"--login={str(s.get('login') or '').strip()}", "--world=0"]
    char = str(s.get("char") or "").strip()
    if char:
        args.append(f"--char={char}")
    point = s.get("point") if s.get("point") in dict(DUNGEON_MODES) else "all"
    args += [f"--dungeon={point}", "--repeat"]
    skip = [k for k, _text in SKIP_TOGGLES if k in skip_selected(s)]
    if skip:
        args.append("--skip=" + ",".join(skip))
    regions = regions_selected(s)
    if regions:
        args.append("--regions=" + ",".join(map(str, regions)))
    if (s.get("travel") or "stone") != "walk":
        args.append("--stone")
    if not s.get("sigil", True):
        args.append("--nosigil")
    post = post_selected(s)
    args.append("--post=" + (",".join(post) or "none"))
    difficulty = difficulty_code(s)
    if difficulty != "NORMAL":
        args.append(f"--difficulty={difficulty}")
    return args


# ---- состояние бота ----
def status(slot=1):
    return read_json(slot_path(slot, "status.json", create=False))


def running(slot=1, st=None, now=None):
    """Бот жив по status.json: running и отметка updated не старше 15 с."""
    st = status(slot) if st is None else st
    now = time.time() if now is None else now
    try:
        return bool(st.get("running") and now - float(st.get("updated") or 0) < BOT_ALIVE_GAP)
    except (TypeError, ValueError):
        return False


def slot_login(slot=1):
    return str(load_settings(slot).get("login") or "")


def token_alive(slot=1):
    """Жив ли сохранённый токен входа (тогда пароль и капча не нужны) - ovk/token_keep.info."""
    try:
        from ovk import token_keep
        return bool(token_keep.alive(token_keep.info(slot_path(slot, "auth_token.json", create=False))))
    except Exception:                      # noqa: BLE001 - окно не должно падать из-за токена
        return False


def stats_lines(slot=1):
    """Строки «Статистика» из stats.json аккаунта (сегодня / этот запуск) - ovk/farm_stats.py."""
    try:
        from ovk import farm_stats
        day, session, current = farm_stats.snapshot(slot_path(slot, "stats.json", create=False))
        return list(farm_stats.summary_lines(day, session, current))
    except Exception:                      # noqa: BLE001
        return []


def mask_login(login):
    login = str(login or "")
    name, at, domain = login.partition("@")
    return (name[:3] + "***" + at + domain) if at else (login[:3] + "***" if login else "")


def mask_text(text):
    import re
    email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
    return email.sub(lambda m: mask_login(m.group(0)), str(text))


def stop(slot=1):
    """Мягкая остановка: бот закончит данж (если внутри) и выйдет сам."""
    path = slot_path(slot, "stop.flag")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(str(time.time()))
    except OSError:
        pass


def mark_stopped(slot=1, phase="прерван"):
    """Бот не допишет status.json (процесс убит) - отметить за него, как panel.kill_slot."""
    st = status(slot)
    st.update(phase=phase, running=False, updated=time.time())
    try:
        write_json(slot_path(slot, "status.json"), st)
    except OSError:
        pass


def clear_stop(slot=1):
    try:
        os.remove(slot_path(slot, "stop.flag", create=False))
    except OSError:
        pass


def answer_captcha(slot, text):
    path = slot_path(slot, "captcha_answer.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(str(text or "").strip())
        return True
    except OSError:
        return False


def captcha_path(st):
    cap = st.get("captcha") or {}
    path = cap.get("path") if isinstance(cap, dict) else None
    return path if path and os.path.isfile(path) else None


def log_tail(slot=1, size=LOG_TAIL):
    """Последние size байт журнала бота (probe_log.txt), без недописанной первой строки."""
    path = slot_path(slot, "probe_log.txt", create=False)
    try:
        with open(path, "rb") as f:
            f.seek(0, os.SEEK_END)
            end = f.tell()
            f.seek(max(0, end - size))
            raw = f.read()
    except OSError:
        return ""
    text = raw.decode("utf-8", "replace")
    if end > size and "\n" in text:
        text = text.split("\n", 1)[1]
    return text


# ---- учётные записи (accounts.json) ----
def accounts():
    """{логин: запись} из accounts.json (пароли зашифрованы, см. ovk/secret_store)."""
    return read_json(os.path.join(BASE, "accounts.json"), failed=False) or {}


def logins():
    return sorted((accounts().get("accounts") or {}), key=str.casefold)


def chars(login=None):
    accs = accounts().get("accounts") or {}
    if login:
        return sorted({str(c) for c in (accs.get(login) or {}).get("chars") or []}, key=str.casefold)
    names = []
    for rec in accs.values():
        names += [str(c) for c in rec.get("chars") or []]
    return sorted(set(names), key=str.casefold)


def has_password(login):
    return bool(((accounts().get("accounts") or {}).get(login) or {}).get("password"))


def remember(login, password=None):
    from ovk import secret_store
    secret_store.remember(str(login or "").strip(), password)


def forget(login=None):
    from ovk import secret_store
    secret_store.forget(login)


# ---- мелочи для окна ----
def fmt_money(n, sign=False):
    """Деньги игры в меди (1 золото = 100 серебра = 10 000 меди): 12345 -> «1 з 23 с 45 м»."""
    n = int(round(n or 0))
    a = abs(n)
    g, s, c = a // 10000, a // 100 % 100, a % 100
    parts = ([f"{g:,} з".replace(",", " ")] if g else []) + ([f"{s} с"] if s else []) + \
            ([f"{c} м"] if c or not a else [])
    return ("+" if sign and n > 0 else "−" if n < 0 else "") + " ".join(parts)


def fmt_duration(seconds):
    seconds = int(max(0, seconds or 0))
    h, m = seconds // 3600, seconds % 3600 // 60
    return f"{h} ч {m:02d} мин" if h else f"{m} мин"


def fmt_secs(seconds):
    seconds = int(max(0, seconds or 0))
    return f"{seconds // 60}:{seconds % 60:02d}"


def fmt_num(value, default=0):
    """Число из status.json без «30.0» в интерфейсе."""
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def region_percent(prog):
    total = int((prog or {}).get("total") or 0)
    return 0 if total <= 0 else max(0, min(100, round(100.0 * int(prog.get("done") or 0) / total)))


def is_android():
    return bool(os.environ.get("ANDROID_PRIVATE")) or "ANDROID_ARGUMENT" in os.environ


def selfcheck():
    """Быстрая проверка без Kivy: пути, настройки, аргументы, status.json. Пишет ошибки в stdout."""
    problems = []
    if not os.path.isdir(BASE):
        problems.append(f"нет папки приложения: {BASE}")
    s = {"login": "a@b.ru", "char": "Деркалион", "point": "bosses", "skip": ["epic", "stun"],
         "regions": [10, 11, 12], "travel": "walk", "sigil": False, "post": ["vip", "crystals"],
         "difficulty": "FABLED"}
    want = ["--login=a@b.ru", "--world=0", "--char=Деркалион", "--dungeon=bosses", "--repeat",
            "--skip=stun,epic", "--regions=10,11,12", "--nosigil", "--post=vip,crystals",
            "--difficulty=FABLED"]
    got = build_args(s, 1)
    if got != want:
        problems.append(f"build_args: {got} != {want}")
    if build_args({}) != ["--login=", "--world=0", "--dungeon=all", "--repeat", "--skip=epic",
                          "--stone", "--post=vip,crystals,sell,bank"]:
        problems.append(f"build_args по умолчанию: {build_args({})}")
    if post_selected({"post": []}) != [] or post_selected({}) != list(POST_DEFAULT):
        problems.append("post_selected")
    if fmt_money(12345) != "1 з 23 с 45 м" or fmt_money(0) != "0 м":
        problems.append("fmt_money")
    if mask_login("mkr.one@mail.ru") != "mkr***@mail.ru":
        problems.append("mask_login")
    return problems


if __name__ == "__main__":
    bad = selfcheck()
    for line in bad:
        print("ОШИБКА:", line)
    print(f"appcore: {'ok' if not bad else 'есть ошибки'}; папка {BASE}")
    sys.exit(1 if bad else 0)
