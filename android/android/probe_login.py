"""Пробный вход в игру без клиента: токен сайта -> игровой сервер -> список персонажей. Больше ничего не делает:
в мир не входит, персонажа не выбирает, команд в игре не шлёт. После ответа сервера - отключается.

Запуск:  python probe_login.py
Логин и пароль запоминаются: логин - открыто, пароль - зашифрованным средствами Windows (DPAPI),
поэтому дальше вход идёт без ввода. Забыть пароли: `python probe_login.py --forget`.
Пароль не пишется в журнал (probe_log.txt).
Вход маскируется под программу запуска игры (UA AdobeAIR, Referer app:/desktop-2.0.11.swf, swf-version) - капча
поэтому обычно не спрашивается, но если сайт её всё-таки потребовал, картинка откроется, ответ вводится вручную.

Токен сайта после входа сохраняется в auth_token.json и переиспользуется 2.5 минуты: столько он живёт (клиент
продлевает его через 3 минуты). Продление игрой (`GetNewAuthTokenCommand`) делается сразу после входа и в мире
раз в 2 ч; по замеру 24.11 (`--fresh --verify`, без VPN) продлённый токен пускает и НОВОЕ подключение - вход без
сайта и капчи 3 ч после продления. `--keep-token` - только продлить сохранённый токен (вход, продление, выход;
сайт не трогает), так окно «держит вход», пока бот стоит (ovk/token_keep.py).
Сам файл токена можно удалить - тогда будет полный вход с паролем.
Капча игрового сервиса заявляется решённой пакетом CaptchaCommand (ovk/captcha.py).

Режим наблюдения: `--world=30` (или `--live=30`) входит в мир и пишет состояние каждые 5 с;
`--goto=17363` дополнительно шагает к узлу; `--dungeon=_srv_29` идёт к точке данжа и входит в него
(сервисный узел, поле боя - ovk/service.py) и проходит его (бой, камни, выход - ovk/battle.py; `--nofight` -
только смотреть). `--dungeon=` принимает и id данжа (`1626`), `nearest`, `all` (все данжи карты по очереди)
или список через запятую; `--repeat` - по кругу до конца лимита (ovk/targets.py Route).
`--char=Имя` - каким персонажем входить (иначе первым). `--login=почта` - без вопроса.
"""
import atexit
import getpass
import json
import os
import shutil
import sys
import time
import traceback
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ovk import logclean   # noqa: E402
from ovk import loot as loot_mod   # noqa: E402
from ovk import (advmap, battle, captcha, captcha_ocr, cooldowns, farm_stats, instance, inventory, items,   # noqa: E402
                 ok_proto, passages, postfarm, prophecy, secret_store, service, slots, state, status, targets,
                 token_keep, travel, world)
from ovk.connection import Connection          # noqa: E402
from ovk.site_auth import AuthError, LOCALE, fetch_captcha, make_opener, site_login   # noqa: E402

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
DEVICE_FILE = os.path.join(HERE, "device_id.txt")
# у каждого аккаунта (слота, OVK_SLOT) свои журнал, токен, капча и настройки окна - ovk/slots.py
LOG_FILE = slots.path("probe_log.txt")
TOKEN_FILE = slots.path("auth_token.json")
CAPTCHA_ANSWER = slots.path("captcha_answer.txt")   # ответ капчи, введённый человеком в окне бота
# Окно всегда запускает бота с --no-prompt: у него нет консоли, а NUL-устройство Windows ошибочно отвечает
# isatty()=True. Раньше из-за этого бот «спрашивал пароль» у пустоты: msvcrt.getwch() возвращал символы без
# конца, память росла на ~20 МБ/с до MemoryError и 15 ГБ. Без пароля теперь просто понятная остановка.
NO_PROMPT = "--no-prompt" in sys.argv[1:] or os.environ.get("OVK_NO_PROMPT") == "1"
NEED_PASSWORD = [False]     # вход на сайт не состоялся именно из-за отсутствия пароля (нужен человек)
CAPTCHA_WAIT = 300.0   # с: сколько ждать ответа капчи из окна
REPLY_WAIT = 25.0
REFRESH_WAIT = 10.0
# Сроки верим сохранённому токену. Токен сайта короткий: клиент обновляет его уже через 3 мин после входа
# (Shell.keyRefreshFirstMs), поэтому берём 2.5 мин. Обновлённый игрой живёт до следующего такого же обновления
# (keyRefreshMs = 3 ч) - берём 3 ч.
TOKEN_TTL_SITE = token_keep.TOKEN_TTL_SITE
TOKEN_TTL_GAME = token_keep.TOKEN_TTL_GAME
# «Аренды аккаунта» у сервера НЕТ: молчаливые обрывы входа 23.11, которые за неё принимали, давал VPN.
# Входить снова можно сразу - ждать нечего.
AUTHORIZED = "SiteAuthResultStatus#1"
WORLD = [False, 40.0, None, None]   # [вход в мир, сколько секунд смотреть, куда идти, точка данжа _srv_N]
_LOGIN = [""]   # логин текущего сеанса (для login_once)
CHAR_NAME = [None]   # --char=Имя: каким персонажем входить в мир (иначе первым)
FIGHT = [True]       # --nofight: на поле боя только смотреть (ovk/battle.py не включать)
SIGIL = [True, None]  # --nosigil: не призывать; --sigil=часть имени: какой сигил (иначе самый редкий из сумки)
REPEAT = [False]     # --repeat: данжи по кругу до конца лимита (иначе маршрут один раз)
STONE = [False]      # --stone: переход в зоны камнем телепорта (иначе пешком)
STONE_WAIT = 15.0    # с после входа в регион: ждём, пока станет известно, есть ли камень в сумке
STONE_GAIN = 10.0    # прыгаем камнем по карте, если так выходит короче хотя бы на столько ходов
REGIONS = []         # --regions=10,11,12: карты по порядку (маршрут старого бота); пусто - только текущая карта
SKIP = set()         # --skip=stun,slow,knockback,hex,disorient,epic: какие данжи не фармить (ovk/targets.py SKIP)
POST = {"sell", "bank", "vip", "crystals"}   # --post=sell,bank,vip,crystals | none: постфарм (ovk/postfarm.py)
DIFFICULTY = ["NORMAL"]   # --difficulty=LEGENDARY|FABLED|GODLIKE: тратить пророчества (ovk/prophecy.py)
RULES_FILE = os.path.join(HERE, "panel_settings.json")   # правила предметов окна (item_rules) - общие
SETTINGS_FILE = slots.path("panel_settings.json")        # настройки боя окна этого аккаунта
ROUTE_FILE = slots.path("farm_route.json")   # круг регионов: где и что пройдено (переживает перезапуск)
_route_saved = [None]


def load_route():
    try:
        with open(ROUTE_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def save_route(route):
    """Пишем, только когда сменился регион или список пройденного (не на каждый шаг цикла)."""
    snap = route.snapshot() if route is not None else None
    if snap is None:
        return
    key = (snap["idx"], snap["map"], len(snap["done"]))
    if key == _route_saved[0]:
        return
    try:
        tmp = ROUTE_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(snap, f, ensure_ascii=False)
        os.replace(tmp, ROUTE_FILE)
        _route_saved[0] = key
    except OSError:
        pass
FAILS_MAX = 8        # данжей подряд не пустили - конец (закрытые выбывают из маршрута, это страховка)
# Устойчивость (задача 6). Клиент сам по таймеру ничего не шлёт (в декомпиляции таймера пинга нет), OverBot шлёт
# PingCommand на сервисный узел. Мы: основной узел молчит дольше KEEPALIVE_MAIN - GetNPCStatusesCommand (обычная
# команда клиента, AMInfo.updateNPCStatuses), сервисный - PingCommand. Сервер ничего не шлёт дольше SILENT_MAX -
# связь считаем мёртвой (полуоткрытый TCP не рвётся сам) и переподключаемся.
KEEPALIVE_MAIN = 60.0
KEEPALIVE_SERVICE = 25.0
SILENT_MAX = 240.0
TOKEN_REFRESH_FIRST = 180.0          # как клиент: продлить токен через 3 мин после входа (Shell.keyRefreshFirstMs)
TOKEN_REFRESH_EVERY = token_keep.KEEP_AFTER   # дальше - раз в 2 ч, чаще, чем живёт продлённый (3 ч)
RECONNECT_MAX = 40                   # переподключений подряд; больше - что-то сломано всерьёз (с лимитом - конец)
RECONNECT_PAUSE = (10.0, 30.0, 60.0, 120.0, 300.0)   # пауза перед n-м переподключением подряд (не долбить вход)
RECONNECT_SLOW = 1800.0              # без лимита после RECONNECT_MAX подряд - не сдаёмся, но раз в 30 мин
RECONNECT_STABLE = 1800.0            # связь прожила столько - счёт переподключений подряд с нуля
ROUTE_RESTART = 600.0                # без лимита: маршрут кончился (всё закрыто, смерти подряд) - заново через 10 мин
ROUTE_RESTART_MAX = 3000.0           # всё на откате - ждём ближайший, но не дольше 50 мин (токен живёт 3 ч от продления)
FOREVER = 10 * 365 * 86400.0         # --world=0: «без лимита» - срок, который не наступит
SHUTDOWN_WAIT = 600.0  # с после объявленного выключения сервера - не входить
DEATHS_ROW_MAX = 3   # данжей подряд, брошенных из-за смертей, - маршрут заканчиваем (персонаж слаб для них)
SESSION = [None]     # GameSession текущего входа - сохранить продлённый токен
# То, что переживает переподключение: маршрут и его счётчики, срок запуска (time.time()), сколько раз переподключались.
RUN = {"route": None, "deadline": None, "laps_seen": 0, "runs_since_post": 0, "reconnects": 0, "deaths_row": 0,
       "shutdown_until": 0.0, "forever": False, "reconnects_row": 0, "connected_at": 0.0, "rejoins": 0,
       "unreach_logged": set(),   # (карта, данж) - уже писали в журнал, что до него не дойти
       "loot": loot_mod.Loot()}   # «Добыча за сессию» - на весь запуск, переподключения не обнуляют
COOLDOWNS = [None]  # ovk/cooldowns.Cooldowns персонажа - откаты данжей (cooldowns.json, между запусками)


def on_cooldown(dungeon_id):
    return COOLDOWNS[0] is not None and COOLDOWNS[0].blocked(dungeon_id)


def cooldown_left(dungeon_id):
    """Сколько секунд данж ещё на откате (0 - открыт) - для умного маршрута (targets.Farm)."""
    return COOLDOWNS[0].left(dungeon_id) if COOLDOWNS[0] is not None and dungeon_id is not None else 0.0


RUN_PAUSE = 6.0     # с между выходом из данжа и входом в следующий
RUN_MIN_LEFT = 180.0  # с: меньше до конца лимита - новый данж не начинаем (не успеем пройти)


LOG_FLUSH_SEC = 0.1    # с: копим строки и пишем пачкой - окно всё равно читает журнал раз в полсекунды
LOG_FLUSH_LINES = 40
_LOG_BUF = []          # строки, ещё не записанные в файл
_LOG_AT = 0.0          # time.monotonic() прошлой записи


def flush_log():
    """Записать накопленные строки в журнал. Файл открываем только на запись и сразу закрываем: окно
    (ovk/logclean) переименовывает его в архив - с открытым файлом Windows бы этого не дала."""
    global _LOG_AT
    if not _LOG_BUF:
        return
    text = "".join(_LOG_BUF)
    _LOG_BUF.clear()
    _LOG_AT = time.monotonic()
    try:
        with open(LOG_FILE, "a", encoding="utf-8", errors="replace") as f:   # сначала в файл
            f.write(text)
    except OSError:
        pass


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    _LOG_BUF.append(line + "\n")
    if len(_LOG_BUF) >= LOG_FLUSH_LINES or time.monotonic() - _LOG_AT >= LOG_FLUSH_SEC:
        flush_log()
    status.update(last_log=status.mask_text(line)[:300])
    try:
        print(line)                                                      # консоль может не осилить символы
    except UnicodeEncodeError:
        print(line.encode("cp866", "replace").decode("cp866"))


atexit.register(flush_log)   # последние строки не теряем при обычном выходе


def dump(msg, raw=b""):
    """Короткий печатный вид сообщения и его байт - для журнала при сбоях."""
    try:
        text = json.dumps(msg, ensure_ascii=False, default=str)
    except Exception:
        text = str(msg)
    if raw:
        text += " | байты: " + raw.hex()
    return text[:4000]


def ok_status(status):
    """Статус входа - AUTHORIZED. 2 и 3 - второй фактор (код/система безопасности)."""
    text = str(status)
    return text == AUTHORIZED or text.rsplit("#", 1)[-1] == "1"


CLIENT_SO = os.path.join(os.environ.get("APPDATA", ""), "overkings", "Local Store", "#SharedObjects",
                         "desktop-2.0.11.swf", "overkings_flash_enter.sol")
DEVICE = [None]   # --device=client: k2 как у установленного клиента (flashId из его SharedObject)


def client_flash_id(path=CLIENT_SO):
    """flashId клиента ПК - то, что он шлёт в LoginCommand.k2 (LoginProcessCMD: SharedObject
    overkings_flash_enter.data.flashId). None - клиента нет."""
    import re
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError:
        return None
    m = re.search(rb"flashId.{1,3}?([0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12})", data, re.S)
    return m.group(1).decode() if m else None


def device_id():
    """Номер устройства (k2 при входе) - как FlashEnter клиента: случайный UID, создаётся один раз.
    --device=client - взять flashId установленного клиента (сервер видит то же устройство, что и у клиента).
    Профиль overbot (основной) без --device шлёт пустой номер, как OverBot."""
    if DEVICE[0] is None and not world.profile()["device"]:
        return ""
    if DEVICE[0] == "client":
        fid = client_flash_id()
        if fid:
            return fid
        log("flashId клиента не найден - номер устройства свой (device_id.txt).")
    if os.path.exists(DEVICE_FILE):
        v = open(DEVICE_FILE, encoding="utf-8").read().strip()
        if v:
            return v
    v = str(uuid.uuid4()).upper()
    open(DEVICE_FILE, "w", encoding="utf-8").write(v)
    return v


def find(o, key):
    """Первое значение поля key где-то внутри o."""
    if isinstance(o, dict):
        if key in o:
            return o[key]
        for v in o.values():
            r = find(v, key)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, key)
            if r is not None:
                return r
    return None


def save_resource_url(sess):
    """Адрес статики игры из ответа сайта - для картинки боя (gfx/resources.py). Только адрес, без токенов."""
    url = ((getattr(sess, "extra", None) or {}).get("resource-url") or "").strip().rstrip("/")
    if not url.startswith("http"):
        return
    path = os.path.join(HERE, "gfx_data", "resource_url.json")
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"resource-url": url}, f)
    except OSError:
        pass


def load_token(login):
    """Сохранённый сеанс для этого логина, если он ещё свежий."""
    try:
        data = json.load(open(TOKEN_FILE, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if data.get("login") != login or not data.get("token") or not data.get("host"):
        return None
    ttl = TOKEN_TTL_GAME if data.get("source") == "game" else TOKEN_TTL_SITE
    if time.time() - float(data.get("saved_at") or 0) > ttl:
        return None
    from ovk.site_auth import GameSession
    return GameSession(login, data["token"], data.get("timestamp") or 0, data["host"], data.get("port") or 0,
                       data.get("server_id") or 0, {})


def save_token(sess, source="site"):
    data = {"login": sess.login, "token": sess.token, "timestamp": sess.timestamp, "host": sess.host,
            "port": sess.port, "server_id": sess.server_id, "source": source, "saved_at": time.time()}
    try:
        json.dump(data, open(TOKEN_FILE, "w", encoding="utf-8"))
    except OSError as e:
        log(f"Токен не сохранён: {e}")


def keep_bad_token():
    """Отложить непригодный токен для разбора и убрать рабочий файл."""
    try:
        os.replace(TOKEN_FILE, TOKEN_FILE + ".bad.json")
    except OSError:
        pass



def open_file(path):
    """Показать файл человеку: Windows - os.startfile, Android (Termux) - termux-open, Linux - xdg-open.
    Нужно для капчи: картинку показываем, человек вводит цифры в консоль (14.12: запуск на телефоне)."""
    try:
        if hasattr(os, "startfile"):
            os.startfile(path)
            return
        import subprocess
        opener = shutil.which("termux-open") or shutil.which("xdg-open")
        if opener:
            subprocess.run([opener, path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
    except (OSError, ValueError):
        pass


def ask_password(prompt):
    """Пароль со звёздочками вместо символов: видно, что печатается, работает Backspace и вставка Ctrl+V.
    getpass на Windows не показывает вообще ничего и портит вставку - поэтому свой ввод."""
    if NO_PROMPT or not console():     # окно/служба без консоли: NUL-устройство Windows отвечает isatty()=True,
        raise EOFError("нет консоли: спросить пароль некого")   # и msvcrt.getwch() крутился бы без конца
    if os.name != "nt":
        return getpass.getpass(prompt)
    import msvcrt
    print(prompt, end="", flush=True)
    buf = []
    while True:
        ch = msvcrt.getwch()
        if ch in ("\r", "\n", "\x1a"):        # Enter или Ctrl+Z - конец ввода
            print()
            return "".join(buf)
        if ch == "\x03":                       # Ctrl+C
            raise KeyboardInterrupt
        if ch in ("\b", "\x7f"):               # Backspace
            if buf:
                buf.pop()
                print("\b \b", end="", flush=True)
            continue
        if ch in ("\x00", "\xe0"):             # стрелки/служебные - второй байт пропускаем
            msvcrt.getwch()
            continue
        if ch == "\t":
            continue
        buf.append(ch)
        print("*", end="", flush=True)


def read_password():
    """Спросить пароль и убедиться, что ввёлся нормально (2026-11-10: вставка портила пароль)."""
    password = ask_password("Пароль (печатается звёздочками): ")
    bad = [c for c in password if ord(c) < 32]
    print(f"Введено символов: {len(password)}" + (f", из них служебных: {len(bad)}" if bad else "") +
          (", есть пробелы по краям" if password != password.strip() else ""))
    return password


def site_session(login):
    """Полный вход на сайте. Пароль - сохранённый или введённый; капча - распознанная или введённая."""
    NEED_PASSWORD[0] = False
    password = secret_store.password(login)
    from_store = bool(password)
    if password:
        log("Пароль взят из сохранённого (DPAPI).")
    log("Вход на сайт (client_auth.php)...")
    if captcha_ocr.available():
        log("Капча будет распознаваться автоматически, человек - только если не выйдет.")
    else:
        log("Распознавания капчи нет (нужен %LOCALAPPDATA%\\ovk-ocr) - ответ придётся вводить вручную.")
    captcha_text, sample, asked = None, None, 0
    opener = make_opener()   # один сеанс сайта: капча привязана к нему
    for _ in range(8):
        if not password:
            try:
                password = read_password()
            except EOFError:   # без консоли (окно, переподключение ночью) спросить некого
                NEED_PASSWORD[0] = True
                log("Пароль не сохранён или не расшифровался на этом компьютере, а спросить некого - "
                    "введите его в окне бота (Аккаунт -> Сохранить вход).")
                return None
            from_store = False
        try:
            sess = site_login(login, password, captcha_text, opener=opener)
            if sample and captcha_text:
                save_answer(sample, captcha_text)   # ответ оказался верным - в копилку примеров
            secret_store.remember(login, password)  # логин и пароль запоминаем для следующих запусков
            save_token(sess)
            save_resource_url(sess)
            return sess
        except AuthError as e:
            if e.code == "ACCOUNT_BAD_LOGIN_OR_PASSWORD" and from_store:
                log("Сохранённый пароль не подошёл - введите заново.")
                secret_store.forget(login)
                password = None
                continue
            if e.code == "CAPTCHA_INCORRECT" and e.captcha_url:
                asked += 1
                path = slots.path("captcha.png")
                try:
                    fetch_captcha(e.captcha_url, opener, path)
                    sample = keep_sample(path)
                except Exception as ce:
                    sample = None
                    log(f"Картинку капчи скачать не вышло ({ce}). Адрес: {e.captcha_url}")
                result = captcha_ocr.solve(path) if asked <= 6 else None
                guess = (result or {}).get("digits") or ""
                if asked <= 6:
                    # Пока есть попытки - перебираем сами, человека не дёргаем:
                    # догадка верна примерно в каждом четвёртом случае, пустая тоже шлётся.
                    if guess:
                        log(f"Капча распознана ({guess}) - пробую.")
                        captcha_text = guess
                    else:
                        log("Капчу разобрать не вышло - беру следующую.")
                        captcha_text = ""
                    continue
                if guess:
                    log(f"Капча распознана нечётко ({guess}) - проверьте картинку.")
                else:
                    log("Капча не распознана - введите ответ с картинки.")
                if not console():   # бот из окна: картинка и поле ответа - в окне бота
                    answer = ask_in_window(path, guess)
                    if not (answer or guess):
                        log("Ответ капчи в окне не введён - вход отложен, попробую позже.")
                        return None
                    captcha_text = answer or guess
                    continue
                open_file(path)
                try:
                    captcha_text = (input(f"Ответ капчи{f' [{guess}]' if guess else ''}: ").strip() or guess)
                except EOFError:
                    if not guess:
                        log("Капчу ввести некому (нет консоли) - вход отложен, попробую позже.")
                        return None
                    captcha_text = guess     # нечёткая догадка лучше, чем ничего
                continue
            log(f"Сайт отказал: {e.code} {e}")
            return None
    log("Капча не принята - прекращаем.")
    return None


def console():
    if NO_PROMPT:   # бот из окна: даже если NUL-устройство притворяется консолью, спрашивать некого
        return False
    try:
        return bool(sys.stdin) and sys.stdin.isatty()
    except (AttributeError, ValueError):
        return False


def ask_in_window(path, guess=""):
    """Бот запущен из окна (консоли нет): картинку капчи показывает окно, человек вводит ответ там.
    Окно пишет ответ в captcha_answer.txt этого аккаунта; ждём до CAPTCHA_WAIT. None - не ввели (или СТОП)."""
    try:
        os.remove(CAPTCHA_ANSWER)
    except OSError:
        pass
    log("Капча: картинка и поле для ответа - в окне бота.")
    status.update(force=True, captcha={"path": path, "guess": guess or "", "at": time.time()},
                  phase="ждёт ответ капчи в окне")
    end = time.time() + CAPTCHA_WAIT
    answer = None
    while time.time() < end and not status.stop_requested():
        try:
            with open(CAPTCHA_ANSWER, encoding="utf-8") as f:
                answer = f.read().strip()
            os.remove(CAPTCHA_ANSWER)
            break
        except OSError:
            time.sleep(0.5)
    status.update(force=True, captcha=None, phase="вход на сайт")
    return answer


def keep_sample(path):
    """Копия капчи в captcha/samples - чтобы накапливать примеры с верными ответами."""
    folder = os.path.join(HERE, "captcha/samples")
    try:
        os.makedirs(folder, exist_ok=True)
        dst = os.path.join(folder, time.strftime("%Y%m%d-%H%M%S") + ".png")
        shutil.copyfile(path, dst)
        return dst
    except OSError:
        return None


def save_answer(sample, answer):
    try:
        with open(sample + ".txt", "w", encoding="utf-8") as f:
            f.write(answer)
    except OSError:
        pass


def refresh_token(conn):
    """Новый токен средствами игры (GetNewAuthTokenCommand) - без сайта и без капчи.
    Так делает сам клиент: Shell.refreshKeyToken через 3 мин после входа, дальше раз в 3 ч.
    """
    conn.send({"_t": "GetNewAuthTokenCommand"})
    end = time.monotonic() + REFRESH_WAIT
    while time.monotonic() < end:
        msg = conn.recv(1.0)
        if not isinstance(msg, dict):
            continue
        t = msg.get("_t")
        log(f"сервер: {t}")
        if t == "GetNewAuthTokenReply":
            token = msg.get("authToken") or {}
            if token.get("token"):
                return str(token["token"]), token.get("timestamp") or 0
            log("В ответе обновления нет токена.")
            return None
        if t in ("CommandErrorReply", "CommandFailedReply"):
            log("Обновление токена отклонено: " + dump(msg, conn.last_raw))
            return None
    log("Ответа на обновление токена нет.")
    return None


def login_once(host, port, token, timestamp):
    """Одно подключение и один LoginCommand. Возвращает (состояние, сообщение, соединение):
    "ok" - вход принят, "rejected" - сервер отказал, "silent" - закрыл молча или не ответил."""
    conn = Connection(host, port, log=log)
    log(f"Подключились к {host}:{port}. Отправляем вход (LoginCommand)...")
    conn.send({"_t": "LoginCommand",
               "authToken": {"_t": "AuthToken", "token": token, "timestamp": float(timestamp or 0)},
               "externalFriendIds": None,
               "k1": "", "k2": device_id(),
               "locale": LOCALE, "login": _LOGIN[0],
               "serialsVersion": ok_proto.SERIALS_CRC,
               # Date.timezoneOffset в AS3 - минуты «UTC минус местное» (Москва: -180), как time.timezone / 60
               "timeZoneOffset": int((time.altzone if time.localtime().tm_isdst > 0 else time.timezone) / 60)})
    end = time.monotonic() + REPLY_WAIT
    try:
        while time.monotonic() < end:
            msg = conn.recv(1.0)
            if msg is None:
                continue
            t = msg.get("_t") if isinstance(msg, dict) else type(msg).__name__
            log(f"сервер: {t}")
            try:
                if captcha.requested(msg):   # капча сервиса: заявляем решение, картинку не распознаём
                    packet = captcha.build(msg.get("captchaLevel"))
                    conn.send(packet)
                    log(f"ОБНАРУЖЕНА КАПЧА, уровень {packet['captchaLevel']} - пакет решения отправлен")
                    continue
                if captcha.failed_entry(msg):
                    log(f"Сервер отклонил вход в сервис (result={msg.get('result')}) - дальше пропуск/повтор.")
                    continue
                if t == "LoginReply":
                    return ("ok" if ok_status(msg.get("status")) else "rejected"), msg, conn
                if t in ("CommandErrorReply", "CommandFailedReply"):
                    return "rejected", msg, conn
            except Exception:   # падение разбора - в журнал, связь не рвём
                log("Сбой обработки сообщения: " + dump(msg, conn.last_raw) + "\n" + traceback.format_exc())
                continue
        log(f"За {REPLY_WAIT:.0f} с ответа на вход нет.")
    except ConnectionError as e:
        log(f"Связь оборвалась: {e}")
    return "silent", None, conn


def show_chars(msg):
    info = msg.get("loginInfo") or {}
    chars = (info.get("characters") or []) if isinstance(info, dict) else []
    log(f"Персонажей: {len(chars)}.")
    for c in chars:
        log(f"   - {find(c, 'name')}, уровень {find(c, 'level')}, класс {find(c, 'clazz')}")
    if _LOGIN[0] and chars:
        secret_store.set_chars(_LOGIN[0], [find(c, "name") for c in chars])   # для --char без --login


def save_unknown(conn):
    """Сохранить неразобранный пакет на диск для разбора."""
    folder = os.path.join(HERE, "unknown")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, time.strftime("%Y%m%d-%H%M%S") + ".bin")
        with open(path, "wb") as f:
            f.write(conn.last_raw)
        return path
    except OSError:
        return ""


TURN_WAIT = 3.0   # с: сколько ждать UpdateTurnPointsNotify после входа в регион, прежде чем идти без запаса


def try_move(conn, world_state, goto):
    """Построить путь по графу, обрезать по запасу ходов (как клиент) и отправить MovementCommand."""
    graph, start = world_state.graph, world_state.map_node
    path = graph.path(start, goto)
    if path is None:
        log(f"[мир] нет пути {start} -> {goto} на карте {world_state.map_id}")
        return
    if not path:
        log(f"[мир] уже стою на узле {goto}")
        return
    points = world_state.turn_points[0] if world_state.turn_points else None
    need = graph.moves(path, start)
    part = graph.reachable(path, start, points)
    if not part:
        log(f"[мир] не хватает ходов даже на первый шаг: есть {points:.1f}, нужно {need:.1f}")
        return
    note = "запас неизвестен" if points is None else f"есть {points:.1f}"
    if len(part) < len(path):
        note += f", хватит на {len(part)} из {len(path)} узлов (до {part[-1]})"
    conn.send(world.move_command(part))
    world_state.start_move(part[-1])
    log(f"[мир] иду {start} -> {part[-1]}: {len(part)} узлов, ходов {graph.moves(part, start):.1f} "
        f"(весь путь {need:.1f}; {note})")


def service_connect(host, port):
    """Второе соединение - сервисный узел (поле боя)."""
    log(f"[данж] подключаюсь к {host}:{port}...")
    return Connection(host, port, log=log)


POLL_BUDGET = 0.08   # с на чтение сервисного узла за один проход цикла


def poll_service(entry, bf_seen, fight=None):
    """Прочитать, что пришло с сервисного узла, но не дольше POLL_BUDGET: на поле боя сообщения идут сплошным
    потоком (23.11 20:23 цикл просидел здесь 2 мин, бой не получал хода). False - узел закрыл связь."""
    svc = entry.service
    stop = time.monotonic() + POLL_BUDGET
    while svc is not None and time.monotonic() < stop:
        try:
            msg = svc.recv(0.02 if fight is not None else 0.05)
        except ConnectionError as e:
            log(f"[данж] сервисный узел закрыл связь: {e}")
            svc.close()
            entry.service_closed()
            if fight is not None:
                fight.closed()
            return False
        if msg is None:
            return True
        t = msg.get("_t") if isinstance(msg, dict) else type(msg).__name__
        if t == "?":
            log("[данж] неразобранный пакет сервисного узла: " + dump(msg, svc.last_raw))
            save_unknown(svc)
            continue
        bf_seen[t] = bf_seen.get(t, 0) + 1
        if entry.state in ("auth", "join"):   # до входа на поле боя - всё, что шлёт узел (разбор обрывов)
            log(f"[данж] сервисный узел прислал {t}: " + dump(msg)[:300])
        try:
            entry.feed_service(msg)
            if fight is not None:
                fight.feed(msg)
        except Exception:
            log("[данж] сбой разбора: " + dump(msg, svc.last_raw) + "\n" + traceback.format_exc())
    return True


def _char_level(login_reply, char_id):
    info = (login_reply or {}).get("loginInfo") or {}
    for item in (info.get("characters") or []) if isinstance(info, dict) else []:
        char = item.get("character") if isinstance(item, dict) else None
        if isinstance(char, dict) and str(char.get("id")) == str(char_id):
            level = char.get("level")
            return int(level) if isinstance(level, (int, float)) else None
    return None


def item_rules():
    """Правила предметов из окна (panel_settings.json, item_rules: имя -> sell/bank/keep) - читаем каждый постфарм."""
    try:
        with open(RULES_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return inventory.clean_rules(data.get("item_rules")) if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def fight_options():
    """Настройки боя из окна (panel_settings.json) - читаем на каждый данж, так что смена в окне действует со
    следующего: run_zigzag, kill_all_at_end, loot_manual, fight_skills {класс: [id умений]}."""
    try:
        with open(SETTINGS_FILE, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    skills = data.get("fight_skills")
    pets = data.get("fight_pets")   # {класс: {"first": id призыва или None - любой, "second": звать ли волков}}
    return {"zigzag": bool(data.get("run_zigzag")), "gather": bool(data.get("kill_all_at_end")),
            "loot_manual": bool(data.get("loot_manual")),   # «Собирать дроп вручную перед выходом»
            "skills": skills if isinstance(skills, dict) else {},
            "pets": pets if isinstance(pets, dict) else {}}


SKILLS_SEEN = os.path.join(HERE, "skills_seen.json")   # умения, что видел бот - список в окне (ставим при бое)


STATS = [None]   # ovk/farm_stats.FarmStats - блок СТАТИСТИКА окна (stats.json), один на процесс


def world_phase(conn, login_reply, seconds, goto=None, dungeon=None):
    """Вход в мир со счётом статистики: время в мире; обрыв связи - «сбой»."""
    if STATS[0] is None:
        STATS[0] = farm_stats.FarmStats()
    STATS[0].started()
    ok = True
    try:
        ok = _world_phase(conn, login_reply, seconds, goto, dungeon)
    except ConnectionError as e:          # отправка посреди шага (поход, магазин, вход в данж)
        log(f"[мир] связь оборвалась: {e}")
        ok = False
    except Exception:
        # любая ошибка кода не должна ронять бота на сутки - уходим на переподключение, вернёмся к делу
        log("[мир] сбой в цикле бота - переподключаюсь:\n" + traceback.format_exc())
        ok = False
    finally:
        STATS[0].stopped()
    if not ok:
        STATS[0].restart()
        try:
            conn.close()
        except OSError:
            pass
    return ok


def _world_phase(conn, login_reply, seconds, goto=None, dungeon=None):
    """Вход в мир, наблюдение состояния и (если задано) шаг к узлу или вход в данж. False - связь оборвалась."""
    stats = STATS[0]
    char_id = world.character_id(login_reply, CHAR_NAME[0])
    if char_id is None:
        if CHAR_NAME[0]:
            log(f"[мир] персонажа «{CHAR_NAME[0]}» на аккаунте нет - вход в мир пропущен (имена - выше).")
        else:
            log("[мир] в ответе на вход нет персонажа - вход в мир пропущен.")
        return True
    world_state = state.World(char_id, graph_loader=advmap.load)
    world_state.set_char_from_login(login_reply, char_id)   # уровень усиления - для тёмных кристаллов
    if world_state.sharp_level is not None:
        log(f"[мир] усиление персонажа (тёмные кристаллы): {world_state.sharp_level}")
    log(f"[мир] входим персонажем {char_id} (профиль {world.PROFILE[0]}, {world.client_type()}, "
        f"версия {world.CLIENT_VERSION})...")
    conn.send(world.enter_world_command(char_id, device_id()))
    if RUN["deadline"] is None:
        RUN["deadline"] = time.time() + seconds
    end = time.monotonic() + max(0.0, RUN["deadline"] - time.time())   # срок - общий на все переподключения
    next_summary = time.monotonic() + 5
    moved = False
    region_at = None
    entry = None
    svc_token = active_service = None
    rejoin_target = None   # бой брошен в данже - заходим в тот же (service.left_inside), цель прежняя
    cluster = ((login_reply or {}).get("loginInfo") or {}).get("clusterId")
    bf_seen = {}
    fight = None
    fight_over = False
    stop_noted = False
    stop_since = None     # когда увидели СТОП
    next_status = 0.0     # когда писать status.json для окна
    sigil = None          # (prototypeId, имя) - из описаний предметов сумки
    stone_checked = False  # описания предметов сумки пришли (знаем, есть ли камень телепорта)
    resolve_seq = None
    world_state.level = _char_level(login_reply, char_id)   # для проверки уровня порталов
    COOLDOWNS[0] = cooldowns.Cooldowns(char_id)   # откаты данжей - из файла, переживают перезапуск
    if COOLDOWNS[0].summary():
        log("[данж] " + COOLDOWNS[0].summary() + " - их пропускаю")
    cd_ask, cd_seq = None, None   # (точка, когда) - спросить срок отката пройденного данжа; seq запроса
    resumed = RUN["route"] is not None
    if resumed:
        route = RUN["route"]
        log(f"[связь] продолжаю маршрут после переподключения: данжей пройдено {route.runs}")
    else:
        route = targets.Farm(dungeon, repeat=REPEAT[0], skip=SKIP, regions=REGIONS,
                             blocked=on_cooldown, left=cooldown_left) if dungeon else None
        RUN["route"] = route
        saved = load_route() if route is not None else None
        if route is not None and route.restore(saved):
            log(f"[путь] продолжаю круг регионов: регион {route.regions[route.idx]}, пройдено в нём "
                f"{route.route.runs if route.route is not None else 0} (сохранено до перезапуска)")
        elif route is not None and route.route_changed(saved):
            route.start_first()
            log(f"[путь] маршрут регионов изменён (был {' -> '.join(map(str, saved['regions']))}) - "
                f"начинаю с первого: {route.regions[0]}")
    if route and SKIP and not resumed:
        log("[данж] не фармлю: " + ", ".join(targets.SKIP[k][0] for k in sorted(SKIP)))
    if route and REGIONS and not resumed:
        log("[путь] маршрут регионов: " + " -> ".join(map(str, REGIONS)) + (" (по кругу)" if REPEAT[0] else ""))
    trip = None           # ovk/travel.Travel - переход на другую карту / прыжок камнем
    pending = None        # данж, ради которого прыгаем камнем по той же карте
    stone = None          # (itemId, рунический?, имя) камня телепорта из сумки
    cur_target = (None, None, "")
    waiting = None        # (id, имя, time.time() конца) - открытые пройдены, ждём отката ближайшего (умный маршрут)
    next_run_at = 0.0     # когда можно начинать следующий данж
    fails_row = 0         # данжей подряд, куда не пустили
    total_kills = 0
    route_seen = route    # route обнуляется, когда данжи кончились, - а счёт для итога нужен
    # кругов учтено и данжей с последнего постфарма - в RUN (переживают переподключение)
    inv = inventory.Inventory()   # сумка и банк - для постфарма
    proph = prophecy.Prophecy(DIFFICULTY[0], lambda lv: prophecy.counts(inv.stocks(), lv), log=log)
    if proph.want != "NORMAL":
        log(f"[данж] сложность: {prophecy.RU[proph.want]} - трачу пророчества (нет их или уровень не открыт - "
            f"обычная)")

    def level_of(banner):    # на какой сложности пойдём в данж баннера - её откат и считаем
        return service._level_enum(proph.plan(banner)) if proph.want != "NORMAL" else None
    post = None           # ovk/postfarm.PostFarm - магазин/банк/VIP-сундуки
    post_due = None       # почему пора в постфарм (сумка почти полна) - начнём, когда стоим на карте
    login_at = time.monotonic()
    next_refresh = login_at + TOKEN_REFRESH_FIRST
    refresh_seq = None
    bag_loot = RUN["loot"]
    bag_loot.rebase()     # что лежит после входа - не добыча
    loot_seq, loot_ask_at = None, 0.0   # свой запрос описаний выпавшего (имя, картинка)

    def start_post(reason):
        p = postfarm.PostFarm(conn, world_state, inv, POST, item_rules(), log=log, reason=reason,
                              on_sold=stats.sold_item, on_bank=stats.deposited_item, on_vip=stats.vip_opened,
                              on_bank_visit=stats.bank_visit,
                              on_crystals=stats.crystals_used)
        p.start()
        return p

    while time.monotonic() < end:
        stats.tick()
        try:
            msg = conn.recv(0.03 if fight is not None else 0.3 if entry and entry.service else 1.0)
        except ConnectionError as e:
            log(f"[мир] связь оборвалась: {e}")
            log("[мир] последнее состояние: " + world_state.summary())
            return False
        if msg is not None:
            t = msg.get("_t") if isinstance(msg, dict) else type(msg).__name__
            try:
                inv.feed(msg)                  # сумка/банк/описания - только смотрит, не забирает
                if t in ("EnterWorldReply", "ContainersDiffNotify", "GetBankStateReply"):
                    # добыча: рост сумки+банка, кроме постфарма (вещи переезжают) и первого взгляда на банк
                    bag_loot.update(inv, counting=post is None and t == "ContainersDiffNotify")
                if loot_seq is not None and msg.get("replyOn") == loot_seq:
                    loot_seq = None              # описания выпавшего - уже в inv.protos
                    continue
                if fight is not None and t == "CooldownNotify":
                    fight.feed(msg)            # откаты умений приходят с основного узла
                if t == "GetServiceInfoReply":   # сроки откатов данжей точки - запомнить
                    for did, name, secs in COOLDOWNS[0].from_banners(msg.get("services"), level_of):
                        log(f"[данж] откат «{name}»: " + (f"откроется через {secs / 60:.0f} мин" if secs
                                                           else "уже открыт"))
                if cd_seq is not None and msg.get("replyOn") == cd_seq:
                    cd_seq = None                # наш вопрос о сроке отката (ответ уже учтён выше)
                    continue
                if entry is not None and entry.feed_user(msg):
                    continue
                if trip is not None and trip.feed(msg):
                    continue
                if post is not None and post.feed(msg):
                    continue
                if refresh_seq is not None and msg.get("replyOn") == refresh_seq:
                    refresh_seq = None
                    token = (msg.get("authToken") or {}) if t == "GetNewAuthTokenReply" else {}
                    if token.get("token") and SESSION[0] is not None:
                        SESSION[0].token, SESSION[0].timestamp = str(token["token"]), token.get("timestamp") or 0
                        save_token(SESSION[0], "game")
                        log("[связь] токен продлён игрой - пригодится для переподключения")
                    else:
                        log(f"[связь] продлить токен не вышло: {t}")
                    continue
                if t == "GetNPCStatusesReply":
                    continue                   # ответ на keepalive
                if t == "ShutdownNotify":
                    # ShutdownNotify{millisLeft до выключения, downtimeDuration - текст «на сколько»}: после
                    # выключения входить раньше SHUTDOWN_WAIT бессмысленно - сервер лежит
                    left = float(msg.get("millisLeft") or 0) / 1000.0
                    RUN["shutdown_until"] = time.time() + left + SHUTDOWN_WAIT
                    log(f"[связь] сервер выключится через {left / 60:.0f} мин (простой: "
                        f"{msg.get('downtimeDuration') or '?'}) - после обрыва подожду")
                    continue
                if t == "ServiceDisconnectNotify":
                    log("[связь] основной узел: связь с сервисом потеряна (ServiceDisconnectNotify)")
                    continue
                if t == "EnterWorldReply":
                    svc_token = msg.get("authToken")
                    active_service = msg.get("activeServiceInfo")
                    if active_service:
                        log(f"[мир] персонаж уже в сервисе: {dump(active_service)}")
                    if active_service and not service.is_battlefield(active_service):
                        # магазин/банк/мастерская - остался открытым с прошлого раза: выходим. Смотрим тип сервиса,
                        # как клиент: hostInfo сервер шлёт и для магазина с банком (журнал 24.11 21:01)
                        conn.send({"_t": "LeaveServiceCommand",
                                   "serviceInstanceId": active_service.get("serviceInstanceId")})
                        log("[мир] это не данж (магазин/банк) - выхожу из него")
                        active_service = None
                if captcha.requested(msg):
                    packet = captcha.build(msg.get("captchaLevel"))
                    conn.send(packet)
                    log(f"[мир] ОБНАРУЖЕНА КАПЧА, уровень {packet['captchaLevel']} - решение отправлено")
                    continue
                if t == "EnterWorldReply":
                    world_state.feed(msg)   # золото, платина, премиум - для «Персонажа в цифрах»
                    bag_loot.update_money(world_state.char.get("money"), counting=False)
                    log(f"[мир] EnterWorldReply: сервисный токен {'есть' if msg.get('authToken') else 'нет'}, "
                        f"вокруг {len(msg.get('relatedCharacters') or [])}")
                    if world.profile()["map_loaded"]:
                        conn.send(world.MAP_LOADED)
                    continue
                if t == "CommandExecutedReply":
                    log("[мир] команда исполнена сервером")
                    continue
                if t in ("CommandErrorReply", "CommandFailedReply"):
                    log("[мир] отказ: " + dump(msg, conn.last_raw))
                    if world_state.moving and world_state.move_ms is None:   # отказ до MovementReply - хода нет
                        world_state.moving = False
                        log(f"[мир] ход к {world_state.move_target} отклонён")
                    continue
                if t == "EnterRegionNotify" and region_at is None:
                    region_at = time.monotonic()
                for event in world_state.feed(msg):
                    log("[мир] " + event)
                if t == "CharEventNotify":   # монеты добычи; выручка постфарма сюда не идёт
                    bag_loot.update_money(world_state.char.get("money"), counting=post is None)
                # сигил: описания предметов сумки (как клиент после входа - ResolveItemPrototypeCommand)
                if (t == "ContainersDiffNotify" and (SIGIL[0] or STONE[0] or proph.want != "NORMAL")
                        and resolve_seq is None
                        and world_state.items):
                    resolve_seq = conn.send({"_t": "ResolveItemPrototypeCommand",
                                             "prototypes": sorted(int(p) for p in world_state.items)})
                if t == "ResolveItemPrototypeReply":
                    inventory.remember(inv.items())   # список для окна «Настроить предметы…»
                if t == "ResolveItemPrototypeReply":
                    stone_checked = True
                if t == "ResolveItemPrototypeReply" and STONE[0] and stone is None:
                    stone = items.pick_teleport(msg.get("prototypes") or [], world_state.item_ids)
                    log(f"[путь] камень телепорта: {stone[2] + (' (рунический)' if stone[1] else ' (свиток)')}"
                        if stone else "[путь] камня телепорта в сумке нет - хожу пешком")
                if t == "ResolveItemPrototypeReply" and SIGIL[0] and sigil is None:
                    protos = msg.get("prototypes") or []
                    found = [p.get("name") for p in protos if items.is_sigil(p)]
                    sigil = items.pick_sigil(protos, SIGIL[1])
                    log(f"[мир] сигилы в сумке: {', '.join(map(str, found)) or 'нет'}"
                        + (f"; призывать буду «{sigil[1]}»" if sigil else ""))
                    status.update(sigil=sigil[1] if sigil else "нет в сумке")
            except Exception:
                log("[мир] сбой разбора: " + dump(msg, conn.last_raw) + "\n" + traceback.format_exc())
        # Связь: keepalive, «тихая» смерть соединения, продление токена (для переподключения без пароля).
        now = time.monotonic()
        if conn.silent() > SILENT_MAX:
            log(f"[связь] основной узел молчит {conn.silent():.0f} с - считаю связь потерянной")
            conn.close()
            return False
        if conn.idle() > KEEPALIVE_MAIN and world_state.map_id is not None:
            conn.send({"_t": "GetNPCStatusesCommand", "locationId": int(world_state.map_id)})
        if entry is not None and entry.service is not None and entry.state == "in_bf" \
                and entry.service.idle() > KEEPALIVE_SERVICE:
            entry.service.send({"_t": "PingCommand"})
        if refresh_seq is None and now >= next_refresh:
            next_refresh = now + TOKEN_REFRESH_EVERY
            refresh_seq = conn.send({"_t": "GetNewAuthTokenCommand"})
        # Ход - один раз, когда известны карта и узел; запас ходов ждём до TURN_WAIT с после входа в регион.
        if (goto and not moved and region_at is not None and world_state.graph and world_state.map_node
                and (world_state.turn_points or time.monotonic() - region_at >= TURN_WAIT)):
            moved = True
            try_move(conn, world_state, goto)
        # Данж: начинаем, когда известны карта, узел и (до TURN_WAIT с) запас ходов; уже в сервисе - сразу.
        # После выхода - следующий по маршруту (route), пока есть время.
        if trip is not None:
            trip.tick()
            if trip.used_stone and trip.stone and stone and trip.stone[0] == stone[0] and not stone[1]:
                stone = None    # свиток одноразовый - следующий раз найдём заново (если есть ещё)
                resolve_seq = None
            if trip.state == "done":
                trip = None
                next_run_at = time.monotonic() + (1.0 if pending else RUN_PAUSE)
            elif trip.state == "failed":
                if pending is None:
                    log(f"[путь] регион {trip.dest} пропускаю: {trip.error}")
                    stats.region_skipped()
                    if route is not None:
                        route.travel_failed(trip.dest)
                trip = None       # прыжок к данжу не вышел - к нему пешком (pending остаётся)
                next_run_at = time.monotonic() + 1.0
        if post is not None:
            try:
                post.tick()
            except Exception:
                log("[сумка] сбой: " + traceback.format_exc())
                post.abort()
            if post.done:
                stats.service_done()
                post, post_due, RUN["runs_since_post"] = None, None, 0
                next_run_at = time.monotonic() + 1.0
        if cd_ask and entry is None and trip is None and post is None and time.monotonic() >= cd_ask[2]:
            # как подсказка клиента при наведении на точку: GetServiceInfo -> баннер со сроком отката
            if world_state.map_id == cd_ask[1]:
                cd_seq = conn.send(service.get_service_info(cd_ask[1], cd_ask[0]))
            cd_ask = None
        if (route and entry is None and trip is None and post is None and svc_token
                and time.monotonic() >= next_run_at
                and not status.stop_requested()
                # 25.11 17:14: маршрут выбрал «на карту 13» через секунду после входа, а камень в сумке находится
                # только по ResolveItemPrototypeReply - бот пошёл пешком тремя порталами. Камень включён - ждём
                # разбора сумки (не дольше STONE_WAIT с после входа в регион)
                and (not STONE[0] or stone_checked or active_service
                     or (region_at is not None and time.monotonic() - region_at >= STONE_WAIT))
                and (active_service or (region_at is not None and world_state.graph and world_state.map_node
                                        and (world_state.turn_points or time.monotonic() - region_at >= TURN_WAIT)))):
            if active_service:
                target = rejoin_target or service.active_target(active_service, world_state.map_id)
                rejoin_target = None
            elif pending is not None:   # после прыжка камнем (или неудачного прыжка) - тот же данж
                target, pending = pending, None
            elif POST and post_due:      # сумка почти полна - сначала магазин и банк
                post = start_post(post_due)
                continue
            else:
                left_s = end - time.monotonic()
                target = None
                if left_s < RUN_MIN_LEFT:
                    log(f"[данж] до конца лимита {left_s / 60:.1f} мин - новый данж не начинаю")
                else:
                    graph, node = world_state.graph, world_state.map_node

                    def cost(nodes, g=graph, n=node, m=world_state.map_id):
                        return passages.cost(g, m, n, nodes)      # по дорогам, а нет - через переходы карты
                    kind, what = route.next(world_state.map_id, node, cost)
                    save_route(route)
                    fresh = sorted(route.unreachable - RUN["unreach_logged"])
                    if fresh:
                        RUN["unreach_logged"] |= set(fresh)
                        log(f"[данж] пропускаю - с узла {node} не дойти даже через переходы карты: "
                            + ", ".join(f"«{n}» (карта {m})" for m, n in fresh))
                    lap_done = RUN["laps_seen"] < route.laps
                    while RUN["laps_seen"] < route.laps:
                        RUN["laps_seen"] += 1
                        stats.lap()
                    # регион зачищен (дальше переход / круг / конец) - постфарм, как service_step старого бота
                    if POST and RUN["runs_since_post"] and (kind in ("travel", "done", "wait") or lap_done):
                        post = start_post("регион зачищен")
                        continue
                    use_stone = stone if STONE[0] else None
                    if kind == "wait":
                        # умный маршрут: открытых данжей нет - к тому, чей откат кончится раньше, и ждём у входа
                        wmap, wpoint, wid, wname, wleft = what
                        first = waiting is None or waiting[0] != wid or waiting[3] != world_state.map_id
                        waiting = (wid, wname, time.time() + wleft, world_state.map_id)
                        status.update(wait_until=waiting[2])
                        if wmap != world_state.map_id:
                            log(f"[данж] открытые данжи пройдены; раньше всех откроется «{wname}» (карта {wmap}) "
                                f"через {wleft / 60:.0f} мин - иду туда")
                            item = targets.find_dungeon(wmap, wid)
                            tp = targets.best_teleport(wmap, [item]) if (use_stone and item) else None
                            trip = travel.Travel(conn, world_state, wmap, log=log, stone=use_stone,
                                                 point=tp[0] if tp else None)
                            trip.start()
                            continue
                        if first:
                            log(f"[данж] открытые данжи пройдены; жду отката «{wname}» - откроется через "
                                f"{wleft / 60:.0f} мин ({time.strftime('%H:%M', time.localtime(waiting[2]))}), "
                                f"подхожу к входу")
                            svc = graph.services.get(wpoint) if wpoint else None
                            path = graph.path_to_any(node, svc["nodes"]) if svc and svc.get("nodes") else None
                            if path:
                                try_move(conn, world_state, path[-1])
                        next_run_at = time.monotonic() + max(5.0, min(wleft + 3.0, 60.0))   # раз в минуту сверить
                        continue
                    if waiting is not None:
                        waiting = None
                        status.update(wait_until=None)
                    if kind == "travel":
                        tp = targets.best_teleport(what, route.candidates(what)) if use_stone else None
                        trip = travel.Travel(conn, world_state, what, log=log, stone=use_stone,
                                             point=tp[0] if tp else None)
                        trip.start()
                        continue
                    if kind == "dungeon":
                        target = what
                        # С камнем: данж далеко пешком, а от точки телепорта близко - сначала прыжок камнем.
                        item = targets.find_dungeon(world_state.map_id, what[1]) if what[1] else None
                        tp = targets.best_teleport(world_state.map_id, [item]) if (use_stone and item) else None
                        walk = cost(graph.services[what[0]]["nodes"]) if tp and what[0] in graph.services else None
                        if tp and walk is not None and walk > tp[1] + STONE_GAIN:
                            log(f"[путь] до «{what[2]}» пешком {walk:.0f} ходов, от точки {tp[0]} - {tp[1]:.0f}: "
                                f"прыгаю камнем")
                            pending = target
                            trip = travel.Travel(conn, world_state, world_state.map_id, log=log, stone=use_stone,
                                                 point=tp[0])
                            trip.start()
                            continue
                        gnodes = graph.services[what[0]]["nodes"] if what[0] in graph.services else []
                        if gnodes and node not in gnodes and graph.path_to_any(node, gnodes) is None:
                            # данж на другом участке дорог карты - сначала через переход(ы), потом к нему пешком
                            pending = target
                            trip = travel.Travel(conn, world_state, world_state.map_id, log=log, goal=gnodes,
                                                 goal_name=what[2])
                            trip.goal_point = what[0]
                            trip.start()
                            continue
                    else:
                        log(f"[данж] {what}" + (f" (данжей пройдено {route.runs})" if route.runs else
                                               f" - на карте {world_state.map_id} нечего проходить с узла {node}"))
                if target is None:
                    route = None
                    RUN["route_end"] = "empty"     # всё пройдено/на откате - новый маршрут после ближайшего отката
                    end = min(end, time.monotonic() + 15)
                    continue
                log(f"[данж] цель: {target[2]} ({target[0]}" + (f", данж {target[1]}" if target[1] else "") + ")")
            cur_target = target
            stats.location_started(world_state.map_id, target[2])
            entry = service.DungeonEntry(conn, service_connect, world_state, target[0], char_id, svc_token, cluster,
                                         LOCALE, log=log, active_service=active_service, want_id=target[1],
                                         prophecy=proph if proph.want != "NORMAL" else None)
            active_service = None    # следующий данж - уже обычным входом
            fight, fight_over = None, False
            entry.start()
        if entry is not None:
            if entry.service is not None:
                poll_service(entry, bf_seen, fight)
            entry.tick()
            if FIGHT[0] and fight is None and entry.state == "in_bf" and entry.join:
                def leaving(e=entry):
                    e.leaving = True
                battle.SKILLS_FILE = SKILLS_SEEN
                fight = battle.Battle(entry.service, entry.join, log=log, on_leaving=leaving,
                                      sigil=sigil if SIGIL[0] else None, on_death=stats.death,
                                      options=fight_options())
                fight.background = [int(i) for i in (entry.content or {}).get("backgroundImageId") or []]
            if fight is not None and not fight.done:
                try:
                    fight.tick()
                except Exception:
                    log("[бой] сбой: " + traceback.format_exc())
            if fight is not None and fight.done and not fight_over:
                # бой может кончиться и в poll_service (23.11 21:57 узел закрылся после камня выхода)
                fight_over = True
                total_kills += fight.kills if isinstance(getattr(fight, "kills", None), int) else 0
                stats.battle(getattr(fight, "kills", 0), getattr(fight, "rooms", 0), getattr(fight, "sigil_used", 0))
                if service.left_inside(entry, fight) and route is not None:
                    # бой брошен, а персонаж в данже: дальше по маршруту не уйти (ходы отклоняются) - как старый
                    # бот, заходим в него снова и начинаем бой заново (камни и позиция - с нуля); не вышло
                    # REJOIN_MAX раз - выходим из сервиса и дальше по маршруту
                    RUN["rejoins"] += 1
                    info = entry.service_info
                    entry.service.close() if entry.service is not None else None
                    entry, fight = None, None
                    if RUN["rejoins"] <= service.REJOIN_MAX:
                        log(f"[данж] персонаж остался в данже - захожу снова и начинаю бой заново "
                            f"({RUN['rejoins']}/{service.REJOIN_MAX})")
                        active_service, rejoin_target = info, cur_target
                        next_run_at = time.monotonic() + RUN_PAUSE
                        continue
                    log("[данж] заход заново не помог - выхожу из данжа (LeaveServiceCommand) и дальше по маршруту")
                    conn.send({"_t": "LeaveServiceCommand", "serviceInstanceId": info.get("serviceInstanceId")})
                    RUN["rejoins"] = 0
                    stats.location_failed()
                    if cur_target[0] is not None:
                        route.failed(cur_target[0], cur_target[1])
                    fails_row += 1
                    next_run_at = time.monotonic() + RUN_PAUSE * 2
                    continue
                RUN["rejoins"] = 0
                if fight.state == "exited":
                    stats.location_passed()
                else:
                    stats.location_failed()      # смерти уже посчитаны в бою (on_death)
                if fight.state != "exited" and route is not None:
                    # не прошли (умирал больше RESPAWN_MAX раз / узел закрылся / данж слишком долгий) - на сутки
                    # это не повод заканчивать: данж из маршрута вон, дальше по маршруту. Если персонаж ещё в
                    # сервисе, следующий вход вернёт его туда (OTHER_SERVICE_IS_ACTIVE -> тот же узел).
                    if fight.state == "dead":
                        RUN["deaths_row"] += 1
                        if cur_target[0] is not None:
                            route.failed(cur_target[0], cur_target[1])
                    fails_row += 1
                    if entry.service is not None:
                        entry.service.close()
                    entry, fight = None, None
                    if RUN["deaths_row"] >= DEATHS_ROW_MAX or fails_row >= FAILS_MAX:
                        log(f"[данж] подряд не пройдено {fails_row} (из-за смертей {RUN['deaths_row']}) - "
                            f"заканчиваю маршрут")
                        route = None
                        RUN["route_end"] = "fails"
                        end = min(end, time.monotonic() + 15)
                    else:
                        log(f"[данж] «{cur_target[2]}» не пройден - дальше по маршруту через {RUN_PAUSE * 2:.0f} с")
                        next_run_at = time.monotonic() + RUN_PAUSE * 2
                    continue
                if fight.state == "exited" and cur_target[1] is not None:
                    COOLDOWNS[0].passed(cur_target[1])          # на откате; точный срок - спросим точку
                    if cur_target[0]:
                        cd_ask = (cur_target[0], world_state.map_id, time.monotonic() + 2.0)
                if fight.state == "exited" and route is not None:
                    route.finished(cur_target[0], cur_target[1])
                    save_route(route)
                    fails_row = 0
                    RUN["deaths_row"] = 0
                    RUN["runs_since_post"] += 1
                    free = inv.free()
                    if POST and free is not None and free <= inventory.BAG_FREE_MIN:
                        post_due = f"в сумке свободно {free}"
                    log(f"[данж] пройден: {cur_target[2]}; всего данжей {route.runs} - через "
                        f"{RUN_PAUSE:.0f} с следующий по маршруту")
                    status.update(runs=route.runs)
                    if entry.service is not None:
                        entry.service.close()
                    entry = None
                    next_run_at = time.monotonic() + RUN_PAUSE
                    continue
                # гибель/сбой или маршрута нет - ещё 15 с посмотреть и уйти
                end = min(end, time.monotonic() + 15)
            if (entry is not None and entry.state == "failed" and entry.join is None and route is not None
                    and fight is None):
                # не пустили в данж (закрыт, нет ключа...) - этот данж из маршрута вон, берём следующий.
                # На откате - не вон: срок уже записан (cooldowns), откроется - маршрут возьмёт его снова.
                on_cd = str(entry.error or "").startswith("на откате")
                if cur_target[0] is not None and (not on_cd or cur_target[1] is None):   # без id откат не учесть
                    route.failed(cur_target[0], cur_target[1])
                if not on_cd:
                    stats.location_failed()
                    fails_row += 1
                if fails_row >= FAILS_MAX:
                    log(f"[данж] {FAILS_MAX} данжей подряд не пускают - заканчиваю")
                    route = None
                    RUN["route_end"] = "fails"
                    end = min(end, time.monotonic() + 15)
                else:
                    log(f"[данж] «{cur_target[2]}» пропускаю: {entry.error}")
                    entry = None
                    next_run_at = time.monotonic() + RUN_PAUSE
        # окно panel.py: состояние раз в полсекунды (сводки считаем только когда пора писать)
        # СТОП мягкий: на пути к данжу уходим сразу, начатый данж сначала доходим (прогресс не бросаем)
        in_dungeon = entry is not None and entry.state in ("enter", "wait_service", "auth", "join", "in_bf")
        if time.monotonic() < next_status:
            continue
        view = fight is not None and status.view_requested()
        next_status = time.monotonic() + (0.25 if view else 0.5)   # картинка открыта - чаще
        stop_now = status.stop_requested()
        if time.monotonic() >= loot_ask_at:   # имена и картинки выпавшего (раз в 10 с, ответа нет - спросим снова)
            # и вещей сумки без описания - для «Инвентаря» в окне
            unknown = sorted(set(bag_loot.unknown(inv)) | set(inv.missing_protos()))
            loot_seq = conn.send({"_t": "ResolveItemPrototypeCommand", "prototypes": unknown}) if unknown else None
            loot_ask_at = time.monotonic() + 10.0
        status.update(force=True,
            phase=("бой" if fight is not None and not fight.done else f"данж: {entry.state}" if entry is not None
                   else f"путь на карту {trip.dest}" if trip is not None
                   else f"постфарм: {post.state}" if post is not None
                   else f"ждёт отката «{waiting[1]}»" if waiting is not None else "в мире"),
            world=dict(status.world_snapshot(world_state), goal=walk_goal(entry, trip, post, cur_target)),
            region_progress=region_progress(route, world_state.map_id),
            hero=world_state.char_snapshot(), loot=bag_loot.snapshot(inv),
            bag=inv.bag_snapshot(),
            dungeon=entry.state if entry is not None else None,
            dungeon_error=getattr(entry, "error", None) if entry is not None else None,
            battle=status.battle_snapshot(fight) if fight is not None else None,
            # картинка боя - только пока её окно открыто (view.flag), иначе лишняя работа
            field=status.field_snapshot(fight) if view else None,
            world_left=None if RUN["forever"] else round(max(0.0, end - time.monotonic())), stopping=stop_now)
        if stop_now:
            if post is not None:
                post.abort()     # из магазина/банка выйти, остальное бросить
                continue
            if stop_since is None:
                stop_since = time.monotonic()
            # бой ещё не подведён (камень выхода тронут, сервис закрыт, итог не посчитан) - до 15 с дождаться
            # итога: 25.11 11:46 СТОП на выходе - данж пройден, но не засчитан и встал на откат
            settle = fight is not None and not fight_over and time.monotonic() - stop_since < 15.0
            if (not in_dungeon or (fight is not None and fight.done)) and not settle:
                log("[мир] остановка по кнопке.")
                break
            if not stop_noted:
                stop_noted = True
                log("[мир] остановка по кнопке - сначала закончим данж (сразу - «Прервать сразу»).")
                end = max(end, time.monotonic() + battle.DUNGEON_MAX)
        if time.monotonic() >= next_summary:
            next_summary = time.monotonic() + 5
            extra = ""
            if entry is not None:
                extra = f"; данж: {entry.state}"
                if fight is not None:
                    extra += "; " + fight.summary()
                elif bf_seen:
                    extra += "; с поля боя: " + ", ".join(f"{k} {v}" for k, v in sorted(bf_seen.items()))
            log("[мир] состояние: " + world_state.summary() + extra)
    log("[мир] состояние на конец: " + world_state.summary())
    route = route or route_seen
    if route is not None or total_kills:
        log(f"[данж] за запуск: данжей пройдено {route.runs if route else '-'}, убито {total_kills}"
            + (f", пророчеств потрачено {proph.used}" if proph.used else ""))
    if fight is not None:
        log("[бой] на конец: " + fight.summary() + (f" ({fight.error})" if fight.error else ""))
        log("[бой] типы сообщений поля боя: " + ", ".join(f"{k} {v}" for k, v in sorted(bf_seen.items())))
    if entry is not None:
        log(f"[данж] итог: {entry.state}" + (f" ({entry.error})" if entry.error else ""))
        if entry.service is not None:
            entry.service.close()
    return True


def run_login(sess, verify=False):
    """Вход по токену. True - принят (и, если получилось, токен продлён), False - нет.

    verify=True проверяет продлённый токен вторым подключением (по умолчанию выключено).
    """
    if not sess.host or not sess.port:
        log("В ответе сайта нет адреса игрового сервера - поля ответа: " + ", ".join(sorted(sess.extra)))
        return False
    _LOGIN[0] = sess.login
    SESSION[0] = sess
    state, msg, conn = "silent", None, None
    for attempt in range(3):   # молчаливый обрыв (сеть, VPN) - повторяем
        status.phase(f"вход в игру, попытка {attempt + 1}/3")
        state, msg, conn = login_once(sess.host, sess.port, sess.token, sess.timestamp)
        if state != "silent" or attempt == 2:
            break
        log("Сервер оборвал молча - повтор через 12 с.")
        time.sleep(12)
    if state == "ok":
        RUN["connected_at"] = time.time()
        log(f"Вход принят. {dump(msg, conn.last_raw)}")
        show_chars(msg)
        status.phase("вход принят")
        if WORLD[0] and not world_phase(conn, msg, WORLD[1], WORLD[2], WORLD[3]):
            conn.close()
            log("Отключились.")
            return DROPPED
    elif state == "rejected":
        status.phase("вход не принят")
        log(f"Вход не принят ({msg.get('status') if msg else 'отказ'}). {dump(msg, conn.last_raw) if msg else ''}")
    else:
        status.phase("сервер не ответил на вход")
        log("Ответа на вход не было - считаем токен непригодным.")
    refreshed = refresh_token(conn) if state == "ok" else None   # продлеваем, пока соединение живое
    conn.close()
    log("Отключились.")
    if state != "ok":
        return False
    if not refreshed:
        return True
    token, ts = refreshed
    if not verify:
        sess.token, sess.timestamp = token, ts
        save_token(sess, "game")
        return True
    log("Проверяю продлённый токен отдельным подключением...")
    state2, msg2, conn2 = login_once(sess.host, sess.port, token, ts)
    conn2.close()
    log("Отключились.")
    if state2 == "ok":
        sess.token, sess.timestamp = token, ts
        save_token(sess, "game")
        log("Продлённый токен принят - годится и на новое подключение, сохраняю.")
    else:
        log(f"Продлённый токен НЕ принят ({state2}) - на новое подключение его не хватает, остаётся токен сайта.")
    return True


def keep_awake():
    """Пока бот фармит, Windows не уходит в сон (25.11 23:21 ПК уснул «System Idle» через 30 мин без мыши - оба
    бота 6 мин молчали и переподключались). Экран гаснуть может - боту он не нужен. Флаг держится за главный поток
    процесса бота и снимается сам, когда бот завершается."""
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        es_continuous, es_system_required = 0x80000000, 0x00000001
        return bool(ctypes.windll.kernel32.SetThreadExecutionState(es_continuous | es_system_required))
    except Exception:
        return False


def main():
    print(__doc__)
    if keep_awake():
        log("[мир] пока бот работает, компьютер не уйдёт в сон (экран гаснуть может)")
    try:
        logclean.tidy([slots.SLOT])   # журнал за прошлые дни - в архив, старше 7 дней - вон (ovk/logclean.py)
    except Exception:
        pass
    status.clear_stop()
    status.reset()
    last = secret_store.last_login()
    given = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--login=")), None)
    char_arg = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--char=")), None)
    if given is None and char_arg:
        given = secret_store.login_for_char(char_arg)   # аккаунт персонажа - по записанным именам
        if given:
            log(f"Аккаунт выбран по персонажу «{char_arg}».")
    if given is not None:   # --login=почта: без вопроса (запуск из скрипта)
        login = given.strip().lstrip("﻿") or last
        print(f"Почта аккаунта: {login}")
    else:
        try:
            # lstrip BOM: PowerShell при `$x | python ...` дописывает его в начало строки
            login = (input(f"Почта аккаунта{f' [{last}]' if last else ''}: ").strip().lstrip("﻿").strip()
                     or last)
        except EOFError:   # запуск без консоли (из скрипта) - берём последний логин
            login = last
            print(f"Почта аккаунта: {login}")
    if not login:
        log("Логин не введён.")
        return 1
    verify = "--verify" in sys.argv
    world_arg = next((a for a in sys.argv if a.startswith("--world")), None)
    if world_arg:
        WORLD[0] = True
        if "=" in world_arg:
            try:
                WORLD[1] = float(world_arg.split("=", 1)[1])
            except ValueError:
                pass
    for arg in sys.argv:
        if arg.startswith("--char="):
            CHAR_NAME[0] = arg.split("=", 1)[1].strip() or None
        if arg == "--nofight":
            FIGHT[0] = False
        if arg == "--nosigil":
            SIGIL[0] = False
        if arg.startswith("--sigil="):
            SIGIL[1] = arg.split("=", 1)[1].strip() or None
        if arg.startswith("--device="):
            DEVICE[0] = arg.split("=", 1)[1].strip() or None
        if arg == "--repeat":              # данжи по кругу до конца лимита
            REPEAT[0] = True
        if arg == "--stone":
            STONE[0] = True
        if arg.startswith("--regions="):
            for part in arg.split("=", 1)[1].split(","):
                if part.strip().isdigit():
                    REGIONS.append(int(part.strip()))
        if arg.startswith("--post="):
            POST.clear()
            POST.update(k.strip() for k in arg.split("=", 1)[1].split(",")
                        if k.strip() in ("sell", "bank", "vip", "crystals", "frags", "destroy"))
        if arg.startswith("--difficulty="):
            want = arg.split("=", 1)[1].strip().upper()
            DIFFICULTY[0] = want if want in prophecy.WANTED else "NORMAL"
        if arg.startswith("--skip="):
            SKIP.update(k.strip() for k in arg.split("=", 1)[1].split(",") if k.strip() in targets.SKIP)
        if arg.startswith("--profile="):   # overbot (основной) | client - см. ovk/world.py PROFILES
            name = arg.split("=", 1)[1].strip()
            if name in world.PROFILES:
                world.PROFILE[0] = name
            else:
                log(f"Неизвестный профиль «{name}», беру {world.PROFILE[0]} (есть: {', '.join(world.PROFILES)}).")
        if arg.startswith("--dungeon="):
            WORLD[0], WORLD[3] = True, arg.split("=", 1)[1]
        if arg.startswith("--goto="):
            WORLD[2] = int(arg.split("=", 1)[1])
        elif arg == "--goto":
            WORLD[0] = True
        elif arg.startswith("--goto") is False and arg.startswith("--live"):
            WORLD[0] = True
            if "=" in arg:
                WORLD[1] = float(arg.split("=", 1)[1])
    if WORLD[0] and WORLD[1] <= 0:   # --world=0: без лимита, до кнопки СТОП
        RUN["forever"] = True
        WORLD[1] = FOREVER
        RUN["deadline"] = time.time() + FOREVER   # и первый вход не вышел - всё равно пробуем дальше
        log("[мир] без лимита времени - работаю до кнопки СТОП.")
    status.update(force=True, account=status.mask_login(login), char=CHAR_NAME[0],
                  mode=("данж " + WORLD[3] + (" · регионы " + ",".join(map(str, REGIONS)) if REGIONS else ""))
                  if WORLD[3] else "мир" if WORLD[0] else "только вход",
                  fight=FIGHT[0], world_seconds=WORLD[1] if WORLD[0] and not RUN["forever"] else None, sigil_off=not SIGIL[0])
    return keep_running(login, connect_once(login, verify, fresh="--fresh" in sys.argv))


def keep_token():
    """--keep-token: продлить сохранённый токен (вход по нему, GetNewAuthTokenCommand, выход). Сайт не трогает:
    нет живого токена - ничего не делает. 0 - продлён, 2 - продлевать нечего, 1 - вход не вышел."""
    tok = token_keep.info(TOKEN_FILE)
    given = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--login=")), None)
    login = (given or (tok or {}).get("login") or "").strip()
    sess = load_token(login) if login else None
    if sess is None:
        log("[вход] держать вход: живого токена нет - продлевать нечего, следующий вход будет через сайт.")
        return 2
    log("[вход] держать вход: продлеваю токен (вход без сайта и сразу выход)...")
    WORLD[0] = False
    status.update = lambda *_a, **_k: None   # status.json - итог прошлого запуска для окна, не затираем
    ok = run_login(sess)
    after = token_keep.info(TOKEN_FILE)
    if ok and after and after["saved_at"] > tok["saved_at"]:
        log(f"[вход] держать вход: токен {token_keep.describe(after)}.")
        return 0
    if ok:
        log("[вход] держать вход: вошли, но продлить токен не вышло - попробую позже.")
        return 1
    # файл не трогаем: молчаливый обрыв бывает и от сети (VPN) - попробуем ещё, пока токен не истёк
    log("[вход] держать вход: вход по токену не вышел - попробую позже.")
    return 1


def region_progress(route, map_id):
    """Для карточки окна: {"map", "done", "total"} - сколько данжей маршрута на этой карте пройдено (на откате)."""
    try:
        got = route.progress(map_id) if route is not None and map_id is not None else None
    except Exception:
        return None
    return {"map": map_id, "done": got[0], "total": got[1]} if got else None


def walk_goal(entry, trip, post, cur_target=None):
    """Куда идёт персонаж по карте - для карты региона в окне: {"point": "_srv_N", "kind", "name"} или None.
    kind: dungeon / portal / shop / bank / workshop."""
    try:
        if trip is not None and getattr(trip, "goal_point", None):      # через переход карты к данжу
            return {"point": trip.goal_point, "kind": "dungeon", "name": getattr(trip, "goal_name", None)}
        if trip is not None and getattr(trip, "hop", None):
            return {"point": trip.hop[2], "kind": "portal", "name": f"на карту {trip.hop[1]}"}
        if post is not None and getattr(post, "point", None):
            kind = str(getattr(post, "kind", None) or "shop")
            return {"point": post.point, "kind": "bank" if kind.startswith("bank") else kind, "name": None}
        if entry is not None and getattr(entry, "point", None) and entry.state in ("walk", "info", "enter"):
            name = cur_target[2] if cur_target and len(cur_target) > 2 else None
            return {"point": entry.point, "kind": "dungeon", "name": name}
    except Exception:
        return None
    return None


def route_pause(why, first_open):
    """Через сколько секунд новый маршрут. Ждать ближайший откат - только когда открытых данжей нет (why
    "empty"). Маршрут кончился неудачами подряд (застрял в данже, не пускают) - обычная пауза: 24.11 22:29 второй
    бот после 8 «не пустили» ждал 50 мин отката, хотя открытые данжи были."""
    pause = ROUTE_RESTART
    if why == "empty" and first_open is not None:   # всё на откате - ждём ближайший (не дольше: токен)
        pause = min(max(pause, first_open + 30.0), ROUTE_RESTART_MAX)
    return pause


def keep_running(login, result):
    """Обрыв в мире - переподключение с возвратом к делу (маршрут и срок - в RUN), пока не вышел срок запуска.
    Без лимита (--world=0) бот не заканчивает сам: маршрут кончился (всё закрыто, смерти подряд) - через
    ROUTE_RESTART заново; переподключения не кончаются - после RECONNECT_MAX подряд реже, раз в RECONNECT_SLOW.
    Возвращает код завершения процесса."""
    forever = RUN["forever"]
    if result == "need_password":
        status.phase("вход не принят")
        log("[связь] для входа на сайт нужен пароль, а спросить его некем - останавливаюсь. "
            "Введите пароль в окне бота (Аккаунт -> Сохранить вход) и запустите снова.")
        return 3
    while WORLD[0] and RUN["deadline"] is not None and (
            result in (DROPPED, "fail", "need_password") or (forever and result == "ok")):
        if status.stop_requested():
            log("[связь] остановка по кнопке - не переподключаюсь.")
            return 0
        if result == "need_password":
            status.phase("вход не принят")
            log("[связь] для входа на сайт нужен пароль, а спросить его некем - останавливаюсь. "
                "Введите пароль в окне бота (Аккаунт -> Сохранить вход) и запустите снова.")
            return 3
        left = RUN["deadline"] - time.time()
        if left < RUN_MIN_LEFT:
            log(f"[связь] до конца срока {left / 60:.1f} мин - не переподключаюсь.")
            break
        if time.time() - RUN["connected_at"] >= RECONNECT_STABLE:   # связь долго жила - счёт подряд с нуля
            RUN["reconnects_row"] = 0
        if result == "ok":   # только без лимита: маршрут кончился - новый маршрут после паузы
            pause = route_pause(RUN.get("route_end"),
                                COOLDOWNS[0].next_open() if COOLDOWNS[0] is not None else None)
            RUN.update(route=None, laps_seen=0, deaths_row=0, reconnects_row=0, route_end=None)
            log(f"[данж] маршрут закончился - через {pause / 60:.0f} мин начну заново (лимита нет, до СТОП)")
            what = "новый маршрут"
        else:
            RUN["reconnects"] += 1
            RUN["reconnects_row"] += 1
            if RUN["reconnects_row"] > RECONNECT_MAX and not forever:
                log(f"[связь] уже {RECONNECT_MAX} переподключений подряд - сдаюсь, нужен человек.")
                return 1
            pause = (RECONNECT_SLOW if RUN["reconnects_row"] > RECONNECT_MAX else
                     RECONNECT_PAUSE[min(RUN["reconnects_row"], len(RECONNECT_PAUSE)) - 1])
            log(f"[связь] переподключение №{RUN['reconnects']} через {pause:.0f} с")
            status.update(reconnects=RUN["reconnects"])
            what = "переподключение"
        pause = max(pause, RUN["shutdown_until"] - time.time())   # сервер выключен - ждём его
        if sleep_or_stop(pause, what):
            return 0
        result = connect_once(login, verify=False, fresh=False)
    return 0 if result in ("ok", "stop") else 1


def sleep_or_stop(seconds, phase):
    """Подождать, проверяя кнопку СТОП. True - нажали."""
    end = time.time() + seconds
    while time.time() < end:
        status.phase(phase, wait_until=end)
        if status.stop_requested():
            return True
        time.sleep(min(2.0, max(0.2, end - time.time())))
    status.update(wait_until=None)
    return False


DROPPED = "dropped"


def connect_once(login, verify, fresh=False):
    """Вход (сохранённый токен, иначе сайт с сохранённым паролем) -> мир.
    "ok" - отработали, "dropped" - связь в мире оборвалась, "fail" - не вошли, "stop" - остановили,
    "need_password" - для входа нужен пароль, а спросить его некем (нужен человек)."""
    if status.stop_requested():
        return "stop"
    # --fresh: новый токен с сайта, как у клиента (его токен выдан за 1 с до подключения), а не сохранённый
    sess = None if fresh else load_token(login)
    if fresh:
        log("--fresh: сохранённый токен не берём - вход на сайт за новым.")
    if sess:
        log(f"Есть сохранённый токен ({sess.host}:{sess.port}) - пробуем без пароля и капчи.")
        result = run_login(sess, verify)
        if result is DROPPED:
            return DROPPED
        if result is not False:
            return "ok"
        log("Токен не подошёл - полный вход на сайт.")
        keep_bad_token()
    status.phase("вход на сайт")
    sess = site_session(login)
    if sess is None:
        return "need_password" if NEED_PASSWORD[0] else "fail"
    log(f"Сайт: вход выполнен, игровой сервер {sess.host}:{sess.port} (узел {sess.server_id}).")
    result = run_login(sess, verify)
    return DROPPED if result is DROPPED else "ok" if result else "fail"


def cli_main():
    """Рабочий процесс бота. Запускается напрямую (python probe_login.py ...) или из exe: окно запускает сам exe
    с --run-bot, и точка входа app.py вызывает cli_main. Разбирает --keep-token / --forget / обычный фарм по argv."""
    if "--forget" not in sys.argv and "--keep-token" not in sys.argv and not instance.acquire(slots.SLOT):
        print("Этот аккаунт уже запущен в другом процессе - второй не нужен.")
        os._exit(2)   # без status/log: их ведёт уже работающий бот, чужую запись не портим
    if "--keep-token" in sys.argv:   # продление из окна: тихо, без вопросов и без «Enter - закрыть»
        try:
            code = keep_token()
        except Exception:
            code = 1
            log("[вход] держать вход: ошибка\n" + traceback.format_exc())
        sys.exit(code)
    try:
        if "--forget" in sys.argv:
            secret_store.forget()
            print("Сохранённые пароли забыты (логин остался).")
            code = 0
        else:
            code = main()
    except KeyboardInterrupt:
        print("\nПрервано.")
        code = 130
    except Exception:
        code = 1
        log("Непойманная ошибка:\n" + traceback.format_exc())
        traceback.print_exc()
    if code == 3:
        status.phase("вход не принят: нужен пароль", running=False, code=code)
    else:
        status.phase("остановлен" if status.stop_requested() else "завершён" if code == 0 else "завершён с ошибкой",
                     running=False, code=code)
    status.clear_stop()
    print(f"\nКод завершения: {code}")
    if not NO_PROMPT and sys.stdin.isatty():   # окно консоли иначе закроется вместе с процессом
        try:
            input("Enter - закрыть окно...")
        except (EOFError, KeyboardInterrupt):
            pass
    sys.exit(code)


if __name__ == "__main__":
    cli_main()
