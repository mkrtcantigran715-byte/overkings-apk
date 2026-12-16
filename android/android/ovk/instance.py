"""Один бот на слот: блокировка файла на всё время работы.

Nuitka onefile запускает настоящий процесс как дочерний. Если убить только bootstrap (то, что вернул
subprocess.Popen), дочерний процесс остаётся сиротой и продолжает работать - именно так после перезапуска
сторожем копились процессы по 15 ГБ. Поэтому:
  - бот при старте берёт блокировку slots/N/instance.lock и держит её до выхода;
  - второй экземпляр того же слота сразу выходит, а не начинает второй вход;
  - окно перед перезапуском может узнать PID живого бота (owner) и убить его дерево процессов.

Блокировка - средствами ОС (msvcrt.locking / fcntl.flock), поэтому снимается сама, когда процесс завершается
или падает: «вечных» lock-файлов не бывает.
"""
import atexit
import os
import subprocess
import sys

from . import slots

_holder = None   # открытый файл с блокировкой; держим ссылку, пока процесс жив


def _lock(f):
    if sys.platform == "win32":
        import msvcrt
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def _unlock(f):
    try:
        if sys.platform == "win32":
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)
    except OSError:
        pass


def _open(path):
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
    f = os.fdopen(fd, "r+b")
    f.seek(0, os.SEEK_END)
    if f.tell() == 0:   # Windows не любит блокировать пустой файл
        f.write(b"0")
        f.flush()
    f.seek(0)
    return f


def _read_pid(path):
    """PID хозяина: он пишется сразу после заблокированного первого байта (сам байт читать нельзя - занят)."""
    try:
        with open(path, "rb") as r:
            r.seek(1)
            return int(r.read().strip() or b"0") or None
    except (OSError, ValueError):
        return None


def acquire(slot=None):
    """True - этот процесс теперь единственный бот слота. Блокировка держится до выхода."""
    global _holder
    if _holder is not None:
        return True
    path = slots.path("instance.lock", slot)
    try:
        f = _open(path)
        _lock(f)
    except OSError:
        return False
    try:
        f.seek(1)   # первый байт под блокировкой - писать в него нельзя
        f.truncate()
        f.write(str(os.getpid()).encode("ascii"))
        f.flush()
    except OSError:
        pass
    _holder = f
    return True


def owner(slot=None):
    """PID живого бота этого слота или None. PID пишется под блокировкой, поэтому ему можно верить."""
    path = slots.path("instance.lock", slot)
    try:
        f = _open(path)
    except OSError:
        return None
    try:
        try:
            _lock(f)
        except OSError:          # файл занят - значит бот жив (другой процесс)
            return _read_pid(path)
        _unlock(f)
        # Блокировка свободна. Windows не мешает взять её второй раз в том же процессе: если в файле наш PID,
        # хозяин - мы сами.
        pid = _read_pid(path)
        return pid if pid == os.getpid() else None
    finally:
        try:
            f.close()
        except OSError:
            pass


def kill_tree(pid):
    """Убить процесс и всех его потомков (Nuitka onefile: bootstrap + рабочий процесс)."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return
    if pid <= 0 or pid == os.getpid():
        return
    if sys.platform == "win32":
        flags = subprocess.CREATE_NO_WINDOW
        try:
            subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags, timeout=15)
        except (OSError, subprocess.SubprocessError):
            pass
        return
    try:
        import signal
        os.kill(pid, signal.SIGKILL)
    except OSError:
        pass


def kill_owner(slot=None):
    """Убить живого бота слота, если он остался (сирота). Возвращает PID или None."""
    pid = owner(slot)
    if pid:
        kill_tree(pid)
    return pid


def release():
    """Отпустить блокировку (обычно не нужно: ОС сделает это при выходе)."""
    global _holder
    if _holder is not None:
        _unlock(_holder)
        try:
            _holder.close()
        except OSError:
            pass
        _holder = None


atexit.register(release)
