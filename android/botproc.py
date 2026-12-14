"""Запуск бота из Android-окна.

На Android отдельного python.exe нет, поэтому бот идёт в дочернем процессе через os.fork(): родитель
остаётся окном Kivy, ребёнок (сразу после fork) уходит в свой сеанс, перенаправляет stdin/stdout/stderr
в журнал и выполняет probe_login.cli_main() с теми же ключами, что панель на ПК. На ПК - обычный
subprocess (как panel.py), чтобы этот же код можно было проверить на Windows.

Общение только через файлы (status.json, stop.flag, captcha_answer.txt, probe_log.txt) - тот же
контракт, что у окна на ПК. Никаких сокетов и pipe между окном и ботом нет.
"""
import os
import signal
import subprocess
import sys
import time
import traceback

import appcore


def _probe_path():
    return os.path.join(appcore.BASE, "probe_login.py")


class BotProcess:
    """Один бот (один аккаунт). На Android - fork, на ПК - subprocess."""

    def __init__(self):
        self.pid = None          # дочерний процесс (fork) или None
        self.proc = None         # subprocess.Popen (только ПК)
        self.slot = 1
        self.started = 0.0

    # ---- состояние ----
    def alive(self):
        if self.proc is not None:
            return self.proc.poll() is None
        if self.pid:
            try:
                done, _code = os.waitpid(self.pid, os.WNOHANG)
            except ChildProcessError:      # уже собран (например, после перезапуска окна)
                self.pid = None
                return False
            except OSError:
                self.pid = None
                return False
            if done == self.pid:
                self.pid = None
                return False
            return True
        return False

    def bot_alive(self, slot=None):
        """Жив ли бот аккаунта: процесс этого окна или status.json (бот мог остаться от прошлого запуска)."""
        slot = self.slot if slot is None else slot
        if slot == self.slot and self.alive():
            return True
        return appcore.running(slot)

    # ---- запуск ----
    def start(self, slot, args):
        slot = max(1, min(appcore.MAX_SLOTS, int(slot or 1)))
        self.kill()
        self.slot = slot
        appcore.clear_stop(slot)
        env = dict(os.environ, OVK_SLOT=str(slot), OVK_NO_PROMPT="1", PYTHONIOENCODING="utf-8")
        if appcore.is_android():
            self._fork(slot, args, env)
        else:
            self._popen(slot, args, env)
        self.started = time.time()

    def _popen(self, slot, args, env):
        log = os.path.join(appcore.slot_dir(slot), "probe_log.txt")
        flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        with open(log, "ab", buffering=0) as out:
            self.proc = subprocess.Popen(
                [sys.executable, "-u", _probe_path(), "--no-prompt"] + list(args),
                cwd=appcore.BASE, stdin=subprocess.DEVNULL, stdout=out, stderr=out,
                creationflags=flags, env=env)

    def _fork(self, slot, args, env):
        """Android: дочерний процесс. Родитель сразу возвращается в Kivy."""
        pid = os.fork()
        if pid:
            self.pid = pid
            return
        # ---- ребёнок: только бот, окно здесь не живёт ----
        code = 1
        try:
            try:
                os.setsid()                    # свой сеанс: кнопка СТОП/смерть окна не тронут бота зря
            except OSError:
                pass
            for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
                try:
                    signal.signal(sig, signal.SIG_DFL)
                except (OSError, ValueError):
                    pass
            log = os.path.join(appcore.slot_dir(slot), "probe_log.txt")
            out = os.open(log, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            null = os.open(os.devnull, os.O_RDONLY)
            os.dup2(null, 0)
            os.dup2(out, 1)
            os.dup2(out, 2)
            if out > 2:
                os.close(out)
            if null > 2:
                os.close(null)
            os.environ.update(env)
            sys.argv = ["probe_login.py", "--no-prompt"] + list(args)
            import probe_login
            try:
                probe_login.cli_main()
                code = 0
            except SystemExit as e:            # cli_main заканчивается sys.exit(код)
                code = int(e.code or 0) if not isinstance(e.code, str) else 0
        except BaseException:                  # noqa: BLE001 - ребёнку нельзя возвращаться в Kivy
            try:
                traceback.print_exc()
            except Exception:
                pass
            code = 1
        finally:
            os._exit(code)

    # ---- остановка ----
    def stop(self, slot=None):
        """Мягко: stop.flag - бот закончит данж (если внутри) и выйдет сам."""
        appcore.stop(self.slot if slot is None else slot)

    def kill_remote(self, slot=None):
        """Бот остался от прошлого запуска окна (его pid в status.json) - добить по pid (Android)."""
        if not appcore.is_android():
            return
        slot = self.slot if slot is None else slot
        try:
            pid = int(appcore.status(slot).get("pid") or 0)
        except (TypeError, ValueError):
            return
        sig = getattr(signal, "SIGKILL", None)
        if pid and sig and pid != os.getpid():
            try:
                os.kill(pid, sig)
            except OSError:
                pass

    def kill(self):
        """Прервать сразу (кнопка «Прервать»)."""
        if self.proc is not None:
            if self.proc.poll() is None:
                try:
                    self.proc.kill()
                except OSError:
                    pass
            try:
                self.proc.wait(5)
            except Exception:
                pass
            self.proc = None
        if self.pid:
            sigs = [s for s in (getattr(signal, "SIGTERM", None), getattr(signal, "SIGKILL", None)) if s]
            for sig in sigs:
                try:
                    os.kill(self.pid, sig)
                except OSError:
                    break
                for _ in range(20):
                    try:
                        done, _code = os.waitpid(self.pid, os.WNOHANG)
                    except ChildProcessError:
                        done = self.pid
                    if done == self.pid:
                        break
                    time.sleep(0.05)
                else:
                    continue
                break
            try:
                os.waitpid(self.pid, os.WNOHANG)
            except (ChildProcessError, OSError):
                pass
            self.pid = None
