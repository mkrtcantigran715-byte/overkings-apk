"""Сложность данжей за пророчества - как в старом боте (bot.py prophecy_level, 13.11) и мобильной версии
(FarmBot.levelFor / enterChoice, FarmGame.prophecies / activateDifficulty).

Протокол (клиент: map2/controller/AMServiceClickCMD.as):
  ActivateDifficultyLevelCommand{difficultyLevel, targetServiceId: баннер.serviceId, useBonus} на основной узел,
  успех - любой ответ на seqId, кроме CommandErrorReply/CommandFailedReply; дальше обычный EnterServiceCommand.
  useBonus=False - групповое пророчество, True - личное. Как старый бот: сначала групповые, личные - когда групповых нет.
Пророчества - предметы сумки (CharacterFull.getGroupProphecyCount / getPersonalProphecyCount): у прототипа есть стат
  уровня (LEGENDARY/FABLED/GODLIKE_DIFFICULTY_LEVEL 5010001/2/3) и DIFFICULTY_ACTIVATOR_KIND_ID 5010010
  (1 COMMON - групповое, 2 DAILY_GIFT - личное). Личные бывают и за достижения (AchievementModel.legendaryUnlocks...) -
  баннер поля боя несёт те же legendaryUnlocks/fabledUnlocks/godlikeUnlocks, их считаем личными.
Баннер (ServiceBattlefieldBanner): allowsChangeDifficultyLevel - можно ли выбирать; difficultyLevel - обычная
  сложность данжа; passedDifficulty - высшая пройденная (открывает следующую); locks - откаты по сложностям;
  ServiceBanner.activatedLevel/activatedAccessible - пророчество на этот данж уже потрачено.
Какая сложность открыта (как в старом боте): легендарная - пройдено что угодно; мифическая - пройдена легендарная и
  выше; божественная - пройдена мифическая или божественная.
"""
import time

LEVEL_IDS = {"EASY": 0, "NORMAL": 1, "HARD": 2, "FABLED": 3, "LEGENDARY": 4, "GODLIKE": 5}   # DifficultyLevel
LEVEL_NAMES = {v: k for k, v in LEVEL_IDS.items()}
WANTED = ("LEGENDARY", "FABLED", "GODLIKE")
RU = {"NORMAL": "обычная", "LEGENDARY": "легендарная", "FABLED": "мифическая", "GODLIKE": "божественная"}
OPENED_BY = {"LEGENDARY": None, "FABLED": ("LEGENDARY", "FABLED", "GODLIKE"), "GODLIKE": ("FABLED", "GODLIKE")}
LEVEL_STAT = {"LEGENDARY": 5010001, "FABLED": 5010002, "GODLIKE": 5010003}
KIND_STAT = 5010010
KIND_GROUP, KIND_PERSONAL = 1, 2
UNLOCKS_FIELD = {"LEGENDARY": "legendaryUnlocks", "FABLED": "fabledUnlocks", "GODLIKE": "godlikeUnlocks"}
WAIT = 8.0           # с ждать ответа на пророчество
FAIL_PAUSE = 3600.0  # пророчество не прошло - час ходим в этот данж на обычной


def _num(value):
    if isinstance(value, dict):
        value = value.get("id")
    try:
        return int(str(value).rsplit("#", 1)[-1])
    except (TypeError, ValueError):
        return None


def level_name(value):
    """"DifficultyLevel#4" / 4 -> "LEGENDARY", None - нет."""
    n = _num(value)
    return LEVEL_NAMES.get(n) if n is not None else None


def enum(name):
    return f"DifficultyLevel#{LEVEL_IDS[name]}"


def activate_command(banner, level, use_bonus):
    return {"_t": "ActivateDifficultyLevelCommand", "difficultyLevel": enum(level),
            "targetServiceId": banner["serviceId"], "useBonus": bool(use_bonus)}


def counts(items_stats, level):
    """(групповых, личных) пророчеств уровня в сумке. items_stats - [(количество, {стат: значение})]."""
    group = personal = 0
    stat = LEVEL_STAT[level]
    for count, st in items_stats:
        if stat not in st or KIND_STAT not in st:
            continue
        kind = _num(st[KIND_STAT])
        if kind == KIND_GROUP:
            group += int(count or 0)
        elif kind == KIND_PERSONAL:
            personal += int(count or 0)
    return group, personal


def bf(banner):
    d = (banner or {}).get("specificDescription")
    return d if isinstance(d, dict) else {}


def opened(banner, want):
    passed = level_name(bf(banner).get("passedDifficulty"))
    need = OPENED_BY.get(want)
    return bool(passed) and (need is None or passed in need)


class Prophecy:
    """Выбор сложности для баннера и учёт неудач. want - уровень из окна ("NORMAL" - не тратить).
    stock(level) -> (групповых, личных) в сумке."""

    def __init__(self, want, stock, log=print, clock=time.monotonic):
        self.want = want if want in WANTED else "NORMAL"
        self.stock, self.log, self.clock = stock, log, clock
        self.failed = {}       # (id данжа, уровень) -> до какого времени не пробовать
        self.used = 0
        self._told_none = False

    def plan(self, banner):
        """Как входить в данж баннера: {"level", "activate": bool, "use_bonus", "why"}.
        level - уровень, на котором войдём (его и проверять на откат)."""
        d = bf(banner)
        base = level_name(d.get("difficultyLevel")) or "NORMAL"
        out = {"level": base, "activate": False, "use_bonus": False, "why": ""}
        want = self.want
        if want == "NORMAL" or not d.get("allowsChangeDifficultyLevel"):
            return out
        if not opened(banner, want):
            out["why"] = (f"{RU[want]} сложность ещё не открыта (пройдено: "
                          f"{RU.get(level_name(d.get('passedDifficulty')), 'нет')})")
            return out
        if level_name(banner.get("activatedLevel")) == want and banner.get("activatedAccessible"):
            return dict(out, level=want, why="пророчество уже потрачено на этот данж")
        did = _num(banner.get("serviceId"))
        if self.failed.get((did, want), 0) > self.clock():
            out["why"] = "пророчество недавно не прошло - пока обычная"
            return out
        group, personal = self.stock(want)
        personal += int(d.get(UNLOCKS_FIELD[want]) or 0)
        if group + personal <= 0:
            if not self._told_none:
                self._told_none = True
                self.log(f"[данж] пророчеств ({RU[want]} сложность) нет - вхожу на обычной")
            out["why"] = "пророчеств нет"
            return out
        self._told_none = False
        return {"level": want, "activate": True, "use_bonus": group <= 0, "why": f"групповых {group}, личных {personal}"}

    def fail(self, banner, level, why):
        self.failed[(_num(banner.get("serviceId")), level)] = self.clock() + FAIL_PAUSE
        self.log(f"[данж] {banner.get('name')}: пророчество не прошло ({why}) - вхожу на обычной, час не пробую")

    def ok(self, banner, level):
        self.used += 1
        banner["activatedLevel"], banner["activatedAccessible"] = enum(level), True
        self.log(f"[данж] {banner.get('name')}: пророчество потрачено - {RU[level]} сложность")
