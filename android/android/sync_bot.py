"""Скопировать исходники бота в android/ перед сборкой APK.

Запуск (из любой папки):  python android/sync_bot.py

Копирует probe_login.py, app_paths.py, ovk/*.py, data/ (каталоги данжей, переходы, графы карт),
cacert.pem и иконку. Папки android/ovk, android/data и android/__pycache__ каждый раз собираются
заново - править их руками бессмысленно (их перезапишет).
"""
import compileall
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILES = ("probe_login.py", "app_paths.py", "cacert.pem")
FOLDERS = ("ovk", "data")
DATA_EXTS = (".py", ".json", ".xml")   # data/: world_links.py, каталоги .json, графы карт advmaps/*.xml


def clean_pycache(folder):
    for name in ("__pycache__",):
        path = os.path.join(folder, name)
        if os.path.isdir(path):
            shutil.rmtree(path, ignore_errors=True)


def sync():
    for name in FILES:
        src = os.path.join(ROOT, name)
        if not os.path.isfile(src):
            raise SystemExit(f"нет файла: {src}")
        shutil.copy2(src, os.path.join(HERE, name))
    for folder in FOLDERS:
        src = os.path.join(ROOT, folder)
        dst = os.path.join(HERE, folder)
        if not os.path.isdir(src):
            raise SystemExit(f"нет папки: {src}")
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        os.makedirs(dst)
        if folder == "data":
            shutil.copytree(src, dst, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.md", "*.tmp"))
        else:
            for name in sorted(os.listdir(src)):
                if name.endswith(".py"):
                    shutil.copy2(os.path.join(src, name), os.path.join(dst, name))
        clean_pycache(dst)
    icon = os.path.join(ROOT, "icon_src", "icon_256.png")
    if os.path.isfile(icon):
        shutil.copy2(icon, os.path.join(HERE, "icon.png"))
    clean_pycache(HERE)


def check():
    ok = True
    for folder in (HERE,) + tuple(os.path.join(HERE, f) for f in FOLDERS):
        if not compileall.compile_dir(folder, quiet=1, force=True):
            ok = False
        clean_pycache(folder)
    return ok


if __name__ == "__main__":
    sync()
    files = sum(1 for _f in os.walk(HERE) for n in _f[2] if n.endswith(".py"))
    print(f"исходники бота скопированы в android/ ({files} .py), иконка и cacert.pem на месте")
    print("синтаксис: ok" if check() else "синтаксис: ЕСТЬ ОШИБКИ")
    sys.exit(0 if check() else 1)
