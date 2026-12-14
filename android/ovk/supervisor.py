"""Работа без присмотра: сторож зависаний и автозапуск с Windows.

Сторож (окно panel.py раз в несколько секунд зовёт Watch.check для каждого аккаунта, бота которого запустило):
  - «завис»: процесс жив, но status.json не обновлялся HANG_SEC (бот пишет его раз в 0.5 с, в паузах - раз в 2 с);
  - «стоит»: STUCK_SEC ничего не меняется - фаза, узел, данж, пройдено, убито, комнаты. Плановые ожидания
    (переподключение, новый маршрут, откат - у них wait_until) и ожидание капчи - не простой;
  - «упал»: процесс вышел сам, хотя СТОП не нажимали (без лимита бот сам не заканчивает).
  Перезапуск - с паузой по счёту перезапусков за RESTART_WINDOW (вход не спамим). «Вход не принят» (неверный
  пароль, бан) - не перезапускаем: нужен человек.
Автозапуск: ярлык Overkings bot.lnk в папке «Автозагрузка» пользователя -> panel.py --autostart: окно само запускает
аккаунты, которые работали, когда окно закрыли или выключили ПК (autorun в настройках аккаунта).
"""
import os
import sys
import time

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
HANG_SEC = 60.0            # status.json не обновлялся - процесс завис (бот пишет его раз в 0.5-2 с; было 180)
STUCK_SEC = 30 * 60.0      # ничего не меняется - бот стоит
GRACE_SEC = 6 * 60.0       # после запуска: вход на сайт, капча, вход в мир - не трогаем
# 25.11 по просьбе пользователя: отвалился или завис - перезапуск через минуту (было 30 с / 2 / 10 / 30 мин за
# 3 ч). Падает раз за разом (5-й перезапуск за час и дальше) - 3 мин, чтобы не спамить входами.
RESTART_PAUSES = (60.0, 60.0, 60.0, 60.0, 180.0)   # пауза перед перезапуском: 1-й, 2-й, ..., дальше
RESTART_WINDOW = 3600.0                         # перезапуски старше - не считаются
NO_RESTART_PHASES = ("вход не принят",)
AUTOSTART_DELAY = 45.0     # после включения ПК - подождать сеть
AUTOSTART_GAP = 90.0       # аккаунты запускаются по одному, не все разом


def fingerprint(st):
    """Что меняется, когда бот работает. Здоровье и враги не берём - они меняются и у застрявшего в бою."""
    w = st.get("world") or {}
    b = st.get("battle") or {}
    return (st.get("phase"), st.get("dungeon"), st.get("runs"), w.get("node"), w.get("region"), w.get("moving_to"),
            b.get("kills"), b.get("rooms"), b.get("state"))


class Watch:
    """Сторож одного аккаунта."""

    def __init__(self):
        self.started = None
        self.mark = None
        self.mark_at = 0.0
        self.restarts = []     # time.time() перезапусков сторожем
        self.seen_updated = 0.0   # последнее «updated», которое удалось прочитать

    def begin(self, now=None):
        """Бот (пере)запущен."""
        now = now or time.time()
        self.started, self.mark, self.mark_at = now, None, now
        self.seen_updated = 0.0

    def check(self, st, alive, now=None):
        """None - всё в порядке; "hang" / "stuck" / "crash" - что случилось."""
        now = now or time.time()
        if self.started is None:
            return None
        if not alive:
            return "crash"
        if st and st.get("updated"):
            self.seen_updated = max(self.seen_updated, float(st["updated"]))
        if now - self.started < GRACE_SEC:
            return None
        if not st or not st.get("updated"):
            # status.json не прочитался (бот как раз заменяет его - на Windows ~4% чтений дают PermissionError;
            # 24.11 21:01 сторож из-за одного такого чтения перезапустил работающего бота): судим по последнему
            # прочитанному «updated»
            return "hang" if now - max(self.seen_updated, self.started) > HANG_SEC else None
        if st.get("captcha") or (st.get("wait_until") or 0) > now:
            self.mark, self.mark_at = None, now     # ждёт человека или плановая пауза - не простой
            return None
        if now - max(self.seen_updated, self.started) > HANG_SEC:
            return "hang"
        fp = fingerprint(st)
        if fp != self.mark:
            self.mark, self.mark_at = fp, now
            return None
        return "stuck" if now - self.mark_at > STUCK_SEC else None

    def restart_pause(self, now=None):
        now = now or time.time()
        self.restarts = [t for t in self.restarts if now - t < RESTART_WINDOW]
        return RESTART_PAUSES[min(len(self.restarts), len(RESTART_PAUSES) - 1)]

    def restarted(self, now=None):
        now = now or time.time()
        self.restarts.append(now)
        self.begin(now)


def fmt_pause(seconds):
    seconds = int(seconds)
    return f"{seconds} с" if seconds < 60 else f"{round(seconds / 60)} мин"


def can_restart(st):
    phase = str(st.get("phase") or "")
    return not any(p in phase for p in NO_RESTART_PHASES)


REASONS = {"hang": "завис (не отвечает)", "stuck": f"стоит на месте {int(STUCK_SEC // 60)} мин",
           "crash": "закрылся сам"}


# ---- автозапуск с Windows ----
def startup_dir():
    return os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows", "Start Menu", "Programs", "Startup")


STARTUP_NAME = "Overkings bot.lnk"


def startup_file():
    return os.path.join(startup_dir(), STARTUP_NAME)


def autostart_on():
    return os.path.isfile(startup_file())


def _ps_quote(text):
    return "'" + str(text).replace("'", "''") + "'"


def set_autostart(on):
    """Включить/выключить запуск окна вместе с Windows: ярлык в «Автозагрузке» этого пользователя (без прав
    администратора). Ярлык делает PowerShell (WScript.Shell) - русские пути в нём не портятся."""
    import base64
    import subprocess
    path = startup_file()
    if not on:
        try:
            os.remove(path)
        except FileNotFoundError:
            pass
        return True
    if _app_paths.frozen():   # exe: ярлык на сам OverkingsBot.exe
        target, arguments = _app_paths.self_exe(), "--autostart"
    else:
        target = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        if not os.path.isfile(target):
            target = sys.executable
        arguments = chr(34) + os.path.join(HERE, 'panel.py') + chr(34) + ' --autostart'
    script = (f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut({_ps_quote(path)}); "
              f"$s.TargetPath = {_ps_quote(target)}; "
              f"$s.Arguments = {_ps_quote(arguments)}; "
              f"$s.WorkingDirectory = {_ps_quote(HERE)}; "
              "$s.Description = 'Overkings bot'; $s.Save()")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-EncodedCommand",
                    base64.b64encode(script.encode("utf-16-le")).decode("ascii")],
                   stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                   creationflags=flags, timeout=30)
    return os.path.isfile(path)
