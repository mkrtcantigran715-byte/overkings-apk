"""Откат данжей: какой данж когда снова пустит - помним между запусками (cooldowns.json).

Пройденный данж закрывается на время: вход отклоняется SERVICE_LOCKED (EnterServiceResult#2). 24.11 бот прошёл пять
данжей в 11:12-11:40 и после перезапуска в 12:02 пошёл в них снова - все пять отказали: маршрут помнил пройденные
только в памяти.

Сколько ждать, говорит сам сервер. В ответе GetServiceInfoReply у баннера поля боя
(ServiceBattlefieldBanner.locks: [ServiceLock{difficulty, unlock}]) unlock - сколько мс осталось (клиент:
ServiceInfoUtil.getDifficultLevelDescription -> «Поле восстановится через: ${timer}», TimeConverter.millisecondsToDate
- длительность). Блокирует замок той сложности, на которой бот входит (difficultyLevel баннера).
GetServiceInfo клиент шлёт и не стоя у точки - подсказка при наведении на точку карты (ToolTipService.resolve ->
ResolveServiceInfoCMD), поэтому после прохода бот спрашивает точку сразу и узнаёт точное время.
Пока точного нет (ответа не было) - PASSED_GUESS.
"""
import json
import os

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником
import time

from . import filelock

FILE = os.path.join(_app_paths.base_dir(), "cooldowns.json")
PASSED_GUESS = 3600.0   # с: пройден, точного срока ещё нет


def _id(value):
    if isinstance(value, dict):
        value = value.get("id")
    try:
        return int(str(value).rsplit("#", 1)[-1])
    except (TypeError, ValueError):
        return None


EPOCH_MS = 1e12   # unlock больше - это момент времени в мс (как читает мобильная версия), меньше - сколько осталось


def _left(unlock, now):
    ms = float(unlock or 0)
    return max(0.0, ms / 1000.0 - now) if ms > EPOCH_MS else ms / 1000.0


def banner_lock(banner, level=None, now=None):
    """Сколько секунд данж баннера ещё закрыт на сложности level (DifficultyLevel: "Name#N"/номер; по умолчанию -
    своя сложность баннера), 0 - открыт, None - не поле боя.
    unlock: подсказка клиента показывает его как «через сколько», мобильная версия (по байт-коду OverBot) сравнивает
    с серверным временем - принимаем оба вида."""
    if not isinstance(banner, dict):
        return None
    bf = banner.get("specificDescription")
    if not isinstance(bf, dict) or "locks" not in bf:
        return None
    diff = level if level is not None else bf.get("difficultyLevel")
    now = time.time() if now is None else now
    left = 0.0
    for lock in bf.get("locks") or []:
        if not isinstance(lock, dict):
            continue
        if diff is not None and lock.get("difficulty") is not None and _id(lock["difficulty"]) != _id(diff):
            continue
        left = max(left, _left(lock.get("unlock"), now))
    return left


class Cooldowns:
    """Откаты данжей одного персонажа. blocked(id) - ещё закрыт; mark / from_banners - записать (и в файл)."""

    def __init__(self, char_id, path=None, clock=time.time):
        self.char, self.path, self.clock = str(char_id), path or FILE, clock
        self.all = self._load()
        self.until = {int(k): float(v) for k, v in (self.all.get(self.char) or {}).items()
                      if str(k).lstrip("-").isdigit() and isinstance(v, (int, float))}
        self._prune()

    def _load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}

    def _prune(self):
        now = self.clock()
        self.until = {k: v for k, v in self.until.items() if v > now}

    def save(self):
        self._prune()
        with filelock.locked(self.path):   # файл общий: 5 ботов не затирают откаты друг друга
            self.all = self._load()   # другой персонаж мог дописать
            self.all[self.char] = {str(k): round(v) for k, v in self.until.items()}
            tmp = f"{self.path}.{os.getpid()}.tmp"   # файл общий для всех аккаунтов: пишем через свой временный
            try:
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump(self.all, f, ensure_ascii=False)
                os.replace(tmp, self.path)
            except OSError:
                pass

    def blocked(self, dungeon_id):
        if dungeon_id is None:
            return False
        return self.until.get(int(dungeon_id), 0) > self.clock()

    def left(self, dungeon_id):
        return max(0.0, self.until.get(int(dungeon_id), 0) - self.clock())

    def mark(self, dungeon_id, seconds):
        if dungeon_id is None:
            return
        if seconds > 0:
            self.until[int(dungeon_id)] = self.clock() + seconds
        else:
            self.until.pop(int(dungeon_id), None)
        self.save()

    def passed(self, dungeon_id):
        """Пройден: закрыт, пока сервер не скажет точнее (не сокращаем уже известный срок)."""
        if dungeon_id is not None and self.left(dungeon_id) < PASSED_GUESS:
            self.mark(dungeon_id, PASSED_GUESS)

    def from_banners(self, banners, level_of=None):
        """Сроки из GetServiceInfoReply. [(id, имя, секунд)] - что стало известно (0 - открыт).
        level_of(баннер) - на какой сложности бот туда пойдёт (пророчества), None - своя сложность баннера."""
        out = []
        for b in banners or []:
            left = banner_lock(b, level_of(b) if level_of else None, now=self.clock())
            did = _id((b or {}).get("serviceId")) if isinstance(b, dict) else None
            if left is None or did is None:
                continue
            if (left > 0) != self.blocked(did) or (left > 0 and abs(self.left(did) - left) > 60):
                out.append((did, b.get("name"), left))
            if left > 0:
                self.until[did] = self.clock() + left
            else:
                self.until.pop(did, None)
        if out:
            self.save()
        return out

    def next_open(self):
        """Через сколько секунд откроется ближайший данж на откате, None - на откате ничего."""
        self._prune()
        return min(self.until.values()) - self.clock() if self.until else None

    def summary(self):
        """«на откате N, ближайший откроется в ЧЧ:ММ» или пусто."""
        self._prune()
        if not self.until:
            return ""
        first = min(self.until.values())
        return f"на откате данжей: {len(self.until)}, ближайший откроется в {time.strftime('%H:%M', time.localtime(first))}"
