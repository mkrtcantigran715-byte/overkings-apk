"""Папка бота (рядом с exe, а при запуске из исходника - рядом с bot.py). Вынесено отдельно, чтобы bot.py и
patterns_map.py определяли её одинаково.

Тонкость сборок:
- Nuitka (onefile) распаковывает код во временную папку, поэтому __file__ и sys.executable ведут ТУДА, а не к exe.
  Путь к самому exe Nuitka кладёт в переменную окружения NUITKA_ONEFILE_DIRECTORY.
- PyInstaller ставит sys.frozen, а exe лежит в sys.executable.
- Запуск из исходника: берём папку этого модуля (__file__).
- Android (python-for-android): файлы приложения - во внутренней папке ANDROID_PRIVATE (доступна на запись).
"""
import os
import sys


def base_dir():
    d = os.environ.get("NUITKA_ONEFILE_DIRECTORY")      # Nuitka onefile: папка исходного exe
    if d:
        return os.path.abspath(d)
    d = os.environ.get("ANDROID_PRIVATE")               # Android: внутренняя папка приложения
    if d:
        return os.path.abspath(d)
    d = os.environ.get("ANDROID_APP_PATH")              # Android (на случай другой сборки p4a)
    if d:
        return os.path.abspath(d)
    if getattr(sys, "frozen", False):                   # PyInstaller
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))   # запуск из исходника


def frozen():
    """Собран ли бот в exe (Nuitka onefile)."""
    return bool(os.environ.get("NUITKA_ONEFILE_DIRECTORY")) or "__compiled__" in globals()


def self_exe():
    """Путь к самому OverkingsBot.exe (onefile), а не к его временной распаковке: рабочие процессы бота, автозапуск
    с Windows и запекание картинки боя запускают именно его (распаковку Nuitka удаляет при закрытии окна)."""
    comp = globals().get("__compiled__")
    folder = os.environ.get("NUITKA_ONEFILE_DIRECTORY") or ""
    for raw in (getattr(comp, "original_argv0", None), sys.argv[0] if sys.argv else None):
        if not raw:
            continue
        for p in (raw, os.path.join(folder, os.path.basename(raw))):
            p = os.path.abspath(p)
            if os.path.isfile(p) and p.lower().endswith(".exe"):
                return p
    return sys.executable


_CPU_V2 = None


def cpu_v2():
    """Есть ли у процессора SSSE3/SSE4.1/SSE4.2 (уровень x86-64-v2) - без них numpy 2.5 падает при загрузке
    (0xC000001D, недопустимая инструкция; у тестера 27.11). Старые процессоры: Core 2, Athlon II, Phenom II и т.п.
    Не Windows или проверка не удалась - считаем, что есть (как раньше)."""
    global _CPU_V2
    if _CPU_V2 is None:
        try:
            import ctypes
            present = ctypes.windll.kernel32.IsProcessorFeaturePresent
            # PF_SSSE3_INSTRUCTIONS_AVAILABLE 36, PF_SSE4_1 37, PF_SSE4_2 38 (у процессоров с SSE4.2 есть и POPCNT)
            _CPU_V2 = all(present(f) for f in (36, 37, 38))
        except Exception:   # noqa: BLE001
            _CPU_V2 = True
    return _CPU_V2


def bundled(name):
    """Файл, вшитый в сборку рядом с кодом (icon.ico). У Nuitka и PyInstaller он во временной распаковке - там же,
    где этот модуль (__file__); при запуске из исходника - рядом с bot.py. Нет там - ищем рядом с exe."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    return p if os.path.isfile(p) else os.path.join(base_dir(), name)
