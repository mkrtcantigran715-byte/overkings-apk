"""Короткий замок общего файла: 5 ботов и окно пишут одни и те же accounts.json, items_seen.json,
skills_seen.json. Раньше каждый делал «прочитать - изменить - записать» без блокировки, и запись одного
процесса могла стереть то, что только что дописал другой (на 3 аккаунтах это было редко, на 5 - чаще).

Замок - файл рядом (path + ".lock"): его создаёт только один процесс (O_CREAT|O_EXCL), остальные ждут
несколько миллисекунд. Процесс упал и оставил замок - через STALE секунд считаем его брошенным и снимаем.
Если замок взять не вышло (папка только для чтения, антивирус и т.п.) - работаем как раньше, без него:
потерять запись целиком хуже, чем изредка перезаписать чужую.
"""
import os
import time
from contextlib import contextmanager

TRIES = 400          # 400 x 5 мс = ждём не дольше 2 с
STEP = 0.005
STALE = 15.0         # с: замок старше - процесс упал, снимаем


@contextmanager
def locked(path):
    """На время блока файл path никто другой из ботов его не читает-пишет. Возвращает, взяли ли замок."""
    lock = path + ".lock"
    have = False
    end = time.monotonic() + TRIES * STEP
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            have = True
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > STALE:   # хозяин замка умер
                    os.remove(lock)
                    continue
            except OSError:
                pass
            if time.monotonic() >= end:
                break                       # не дождались - пишем без замка, как раньше
            time.sleep(STEP)
        except OSError:
            break                           # папка недоступна - без замка
    try:
        yield have
    finally:
        if have:
            try:
                os.remove(lock)
            except OSError:
                pass
