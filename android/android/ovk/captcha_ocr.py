"""Распознавание капчи сайта отдельным Python 3.12 (там onnxruntime + ddddocr + cv2).

Свой Python нужен потому, что под 3.15 у onnxruntime нет пакетов. Путь к нему: переменная окружения
OVK_OCR_PYTHON, иначе %LOCALAPPDATA%\\ovk-ocr\\py\\python.exe. Нет воркера - нет распознавания, вход не ломается:
вызывающий код просто спросит человека.
"""
import json
import os
import subprocess
import sys

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
WORKER = os.path.join(HERE, "tools", "ocr_solve.py")      # ddddocr, второй голос
OWN = os.path.join(HERE, "tools", "ocr_own.py")           # своя обученная модель
MODEL = os.path.join(HERE, "models", "captcha_digits.pt")
TIMEOUT = 25
_unavailable = False


def interpreter():
    """Python с ddddocr или None."""
    path = os.environ.get("OVK_OCR_PYTHON")
    if path and os.path.exists(path):
        return path
    base = os.path.join(os.environ.get("LOCALAPPDATA", ""), "ovk-ocr", "py", "python.exe")
    return base if os.path.exists(base) else None


def available():
    return interpreter() is not None and os.path.exists(WORKER)


def solve(image_path):
    """{"digits": "...", "confident": bool} или None. Сначала своя модель, затем ddddocr."""
    own = _own(image_path)
    if own:
        return own
    return _ddddocr(image_path)


def _own(image_path):
    """Своя модель. Уверенно - только при высокой вероятности всех пяти позиций (порог 0.45:
    по проверке такие капчи верны примерно в 60% случаев, остальные лучше переспросить)."""
    if not (os.path.exists(MODEL) and os.path.exists(OWN)):
        return None
    data = _run(OWN, image_path)
    digits = (data or {}).get("digits") or ""
    if not (len(digits) == 5 and digits.isdigit()):
        return None
    return {"digits": digits, "confident": float(data.get("confidence") or 0) >= 0.45}


def _run(script, image_path):
    try:
        done = subprocess.run([interpreter(), script, image_path], capture_output=True, timeout=TIMEOUT,
                              **_no_window())
    except (OSError, subprocess.SubprocessError):
        return None
    if done.returncode != 0:
        return None
    for line in reversed(done.stdout.decode("utf-8", "replace").splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                return None
    return None


def _ddddocr(image_path):
    global _unavailable
    if _unavailable or not available():
        return None
    try:
        done = subprocess.run([interpreter(), WORKER, image_path], capture_output=True, timeout=TIMEOUT,
                              **_no_window())
    except (OSError, subprocess.SubprocessError):
        _unavailable = True
        return None
    if done.returncode != 0:
        return None
    for line in reversed(done.stdout.decode("utf-8", "replace").splitlines()):
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            data = json.loads(line)
        except ValueError:
            continue
        digits = data.get("digits") or ""
        if not (4 <= len(digits) <= 6 and digits.isdigit()):
            return None
        votes = [v for v in (data.get("votes") or []) if v]
        return {"digits": digits, "confident": bool(votes) and len(set(votes)) == 1 and len(digits) == 5}
    return None


def _no_window():
    """Не показывать окно консоли от воркера в Windows."""
    if sys.platform != "win32":
        return {}
    flags = subprocess.CREATE_NO_WINDOW
    info = subprocess.STARTUPINFO()
    info.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    return {"creationflags": flags, "startupinfo": info}
