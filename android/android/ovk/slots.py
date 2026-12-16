"""Несколько аккаунтов сразу (как «Игра 1..5» старого бота): у каждого аккаунта своё окно и свой бот.

Слот выбирает переменная окружения OVK_SLOT (окно ставит её себе и своему боту). Слот 1 - прежние файлы в
папке бота (ничего не переезжает), слоты 2..MAX - папка slots/N. Свои у слота: журнал, токен, status.json,
stop/view-флаги, статистика, ответ капчи, настройки окна. Общие: accounts.json (логины и пароли через DPAPI),
items_seen / skills_seen, откаты данжей (по персонажу), device_id.
"""
import os

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
MAX = 5


def current():
    try:
        n = int(os.environ.get("OVK_SLOT") or 1)
    except ValueError:
        n = 1
    return n if 1 <= n <= MAX else 1


SLOT = current()


def folder(slot=None, create=True):
    """Папка слота; create=False - только узнать путь (чужой слот смотрим, не создавая папок)."""
    slot = SLOT if slot is None else int(slot)
    if slot <= 1:
        return HERE
    path = os.path.join(HERE, "slots", str(slot))
    if create:
        os.makedirs(path, exist_ok=True)
    return path


def path(name, slot=None, create=True):
    """Файл name этого слота (слот 1 - прежнее место)."""
    return os.path.join(folder(slot, create), name)


def tmp_name(path_):
    """Временный файл для записи общего файла: свой у каждого процесса, иначе два бота мешают друг другу."""
    return f"{path_}.{os.getpid()}.tmp"
