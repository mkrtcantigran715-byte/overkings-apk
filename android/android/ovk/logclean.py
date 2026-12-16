"""Очистка журналов: при круглосуточной работе probe_log.txt и unknown\\ растут без конца.

Журнал аккаунта (probe_log.txt слота) раз в день уходит в архив <папка слота>\\logs\\probe_log_ГГГГ-ММ-ДД.txt
(день - тот, за который он писался; отметка дня - logs\\.day), новый пишется с нуля. Слишком большой (MAX_BYTES)
уходит в архив и посреди дня. Архивы и пакеты unknown\\*.bin старше KEEP_DAYS дней удаляются.

Зовут окно (при запуске и раз в CHECK_EVERY) и сам бот при запуске (если он запущен без окна). Бот открывает журнал
только на время записи строки, поэтому перенос почти всегда проходит; не прошёл (файл как раз пишется) - в
следующий раз.
"""
import os
import time

from ovk import slots

KEEP_DAYS = 7
MAX_BYTES = 50 * 1024 * 1024
CHECK_EVERY = 600.0
LOG_NAME = "probe_log.txt"
ARCHIVE = "logs"
MARK = ".day"


def _day(t):
    return time.strftime("%Y-%m-%d", time.localtime(t))


def _read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().strip() or None
    except OSError:
        return None


def _write(path, text):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


def _free_name(folder, day):
    base = os.path.join(folder, f"probe_log_{day}.txt")
    k = 2
    path = base
    while os.path.exists(path):
        path = base[:-4] + f"-{k}.txt"
        k += 1
    return path


def rotate(slot, now=None, max_bytes=MAX_BYTES):
    """Журнал слота - в архив, если день сменился или он слишком большой. Возвращает путь архива или None."""
    now = time.time() if now is None else now
    home = slots.folder(slot, create=False)
    log = os.path.join(home, LOG_NAME)
    if not os.path.isfile(log):
        return None
    folder = os.path.join(home, ARCHIVE)
    mark = os.path.join(folder, MARK)
    today = _day(now)
    day = _read(mark)
    try:
        size, mtime = os.path.getsize(log), os.path.getmtime(log)
    except OSError:
        return None
    if day is None:                      # первый раз: журнал писался в день последней записи
        day = _day(mtime)
    if day >= today and size < max_bytes:
        if _read(mark) != day:
            os.makedirs(folder, exist_ok=True)
            _write(mark, day)
        return None
    os.makedirs(folder, exist_ok=True)
    target = _free_name(folder, day)
    try:
        os.replace(log, target)
    except OSError:
        return None                      # бот как раз пишет строку - в следующий раз
    _write(mark, today)
    return target


def prune(folder, pattern_ok, keep_days=KEEP_DAYS, now=None):
    """Удалить файлы папки старше keep_days (по времени изменения). Возвращает, сколько удалено."""
    now = time.time() if now is None else now
    gone = 0
    try:
        names = os.listdir(folder)
    except OSError:
        return 0
    for name in names:
        if not pattern_ok(name):
            continue
        path = os.path.join(folder, name)
        try:
            if os.path.isfile(path) and now - os.path.getmtime(path) > keep_days * 86400:
                os.remove(path)
                gone += 1
        except OSError:
            pass
    return gone


def tidy(slot_list=None, now=None, keep_days=KEEP_DAYS):
    """Всё сразу: журналы слотов в архив, старые архивы и старые unknown\\*.bin - вон. (архивы, удалено)."""
    archived, removed = [], 0
    for n in slot_list or range(1, slots.MAX + 1):
        if n > 1 and not os.path.isdir(slots.folder(n, create=False)):
            continue
        got = rotate(n, now)
        if got:
            archived.append(got)
        removed += prune(os.path.join(slots.folder(n, create=False), ARCHIVE),
                         lambda name: name.startswith("probe_log_") and name.endswith(".txt"), keep_days, now)
    removed += prune(os.path.join(slots.HERE, "unknown"), lambda name: name.endswith(".bin"), keep_days, now)
    return archived, removed
