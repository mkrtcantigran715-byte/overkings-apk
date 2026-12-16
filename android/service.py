"""Фоновая служба Overkings (python-for-android service `keeper`, buildozer.spec -> services).

Зачем: окно Kivy на Android при сворачивании/блокировке экрана ставится на паузу (on_pause), а Android
может «заморозить» или убить фоновое приложение вместе с дочерним процессом бота. Foreground-служба
держит приложение в статусе «работает в фоне» (видна в шторке) и держит PARTIAL_WAKE_LOCK: процессор
и сеть не засыпают при погашенном экране, поэтому бот (probe_login.py в дочернем процессе окна)
продолжает фармить.

Сама служба ничего не делает, кроме удержания wakelock и ожидания; если ни один бот не пишет свежий
status.json дольше IDLE_STOP секунд (окно убито/боты остановлены), служба сама завершается.
"""
import os
import time

IDLE_STOP = 90.0          # с без живого бота - служба сама останавливается
WAKE_MINUTES = 15         # wakelock берём с запасом и продлеваем


def _log(base, text):
    try:
        path = os.path.join(base, "service_log.txt")
        if os.path.exists(path) and os.path.getsize(path) > 200000:
            os.replace(path, path + ".old")
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {text}\n")
    except OSError:
        pass


def _prepare_env():
    """Служба p4a запускается отдельным процессом - убедимся, что ANDROID_PRIVATE указывает на files/."""
    if not os.environ.get("ANDROID_PRIVATE"):
        try:
            from jnius import autoclass
            svc = autoclass("org.kivy.android.PythonService").mService
            if svc is not None:
                os.environ["ANDROID_PRIVATE"] = svc.getFilesDir().getAbsolutePath()
        except Exception:                      # noqa: BLE001
            pass


def _acquire_wake():
    """PARTIAL_WAKE_LOCK: экран может быть погашен, но процессор и сеть работают."""
    try:
        from jnius import autoclass
        ctx = autoclass("org.kivy.android.PythonService").mService
        if ctx is None:
            return None
        pm = ctx.getSystemService("power")
        wake = pm.newWakeLock(autoclass("android.os.PowerManager").PARTIAL_WAKE_LOCK, "overkings:bot")
        wake.setReferenceCounted(False)
        wake.acquire(WAKE_MINUTES * 60 * 1000)
        return wake
    except Exception:                          # noqa: BLE001
        return None


def _still_needed(appcore):
    """Есть ли живой бот (свежий status.json running) хотя бы на одном аккаунте."""
    for n in range(1, appcore.MAX_SLOTS + 1):
        try:
            if appcore.running(n):
                return True
        except Exception:                      # noqa: BLE001
            pass
    return False


def _stop_self():
    try:
        from jnius import autoclass
        svc = autoclass("org.kivy.android.PythonService").mService
        if svc is not None:
            svc.stopSelf()
    except Exception:                          # noqa: BLE001
        pass


def main():
    _prepare_env()
    try:
        import appcore
        base = appcore.BASE
    except Exception:                          # noqa: BLE001
        appcore = None
        base = os.environ.get("ANDROID_PRIVATE") or os.environ.get("ANDROID_APP_PATH") or "."
    start = time.time()
    _log(base, "служба запущена")
    wake = _acquire_wake()
    _log(base, "wakelock: " + ("взят" if wake is not None else "недоступен"))
    next_wake = time.time() + WAKE_MINUTES * 60 - 60
    idle_since = start
    while True:
        time.sleep(5)
        now = time.time()
        if wake is not None and now >= next_wake:
            try:
                if not wake.isHeld():
                    wake.acquire(WAKE_MINUTES * 60 * 1000)
                next_wake = now + WAKE_MINUTES * 60 - 60
            except Exception:                  # noqa: BLE001
                pass
        if appcore is not None and _still_needed(appcore):
            idle_since = now
        elif now - idle_since > IDLE_STOP:
            _log(base, "живых ботов нет - служба завершается")
            _stop_self()
            return


if __name__ == "__main__":
    main()
