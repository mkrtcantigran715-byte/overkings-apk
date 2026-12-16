"""Бой и проход данжа на поле боя - по сообщениям сервисного узла, без клиента.

Как устроено у клиента (ovkm-mobile game_ref, ru/bdirect/overkings/battlefield/...):
  * Все команды поля боя идут на сервисный узел (OverkingsCommBus.send(..., true) / sendServicenode).
  * Цель: ChangeFocusCommand{targetId = unitId, focus = UnitFocus ENEMY_FOCUS#0 / ALLY_FOCUS#1}
    (SelectCharFocusCMD). Повторный выбор той же цели = базовый удар класса (CharClass.baseAbility).
  * Умение: CastAbilityRequest{abilityStatName, forceSelf} (AbilityManager.castAbilityImpl). abilityFor:
    ENEMY 3 - нужна цель-враг, ALLY 2 - союзник или себя (forceSelf), ALLY_ONLY 5 - только другой союзник.
    Ответ - CastAbilityNotify{abilityType, action START 1 / TERMINATE 2 / FAIL 3 / BREAK 4, cooldownTime,
    prepareTime, sourceId}. Список умений и откаты - BattlefieldAbilityTear{abilities[BattlefieldAbilityInfo
    {abilityStatName, abilityFor, cooldown, remainingCooldown, enabled}], unitId}.
  * Ход: MoveCommand{x, y} (BFMouseController.moveToPoint), сервер ведёт сам, путь - UpdateCharPositionNotify
    {sourceId, nodes[{t, x, y}], serverTime}.
  * Камень: BattlefieldTouchCommand{id = Obstacle.id, type 0 (TOUCH_ROCK)} (BFTouchCMD). Роли камней
    (FixedGeoObjectRole): EXIT_ONLY 4 - выход из данжа, TELEPORT 5 - переход в следующую комнату;
    EXIT_1/2 и EXIT_ENTER 3 - выходы у входа, их НЕ трогаем (вышли бы, не пройдя).
  * Конец боя в локации: PveFinishedNotify (все монстры побеждены), бой персонажа - UpdateWarstateNotify.

Порядок прохода - как у клиентского бота Overkings-bot-dual (pve_bridge/fight_bridge, проверен в игре):
комнаты одна за другой; игра говорит «в бою» - бой (ближайший враг комнаты; из готовых умений, баффы и маски
тоже, - с самым долгим откатом, иначе базовый удар); «вне боя» - бежим к ближайшему камню впереди (на высоте
монстров впереди, можно зигзагом) и касаемся; не пустил - добиваем оставшихся в комнате; после переноса камень,
у которого оказались (он ведёт назад), больше не трогаем. «Собрать всех»: в бою не останавливаемся, ведём монстров
к камню и бьём всех там.
"""
import json
import math
import os

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником
import time

from . import filelock

DATA = os.path.join(_app_paths.base_dir(), "data", "abilities.json")

ENEMY, NEUTRAL, ALLY = 0, 1, 2                       # UnitRelation
FOR_ALLY, FOR_ENEMY, FOR_ALLY_ONLY = 2, 3, 5          # BattlefieldAbilityInfo.abilityFor
START, TERMINATE, FAIL, BREAK = 1, 2, 3, 4            # CastAbilityNotify.action
LEAVE_NORMAL, LEAVE_DEATH = 0, 1                      # BattlefieldLeaveNotify.leaveType
ARRIVAL_AHEAD = 80      # камень входа - сзади или под ногами (живой перенос: 44 позади); выход комнаты был в 116 впереди
EXIT_ONLY, TELEPORT = 4, 5                            # FixedGeoObjectRole
STONE_ROLES = (EXIT_ONLY, TELEPORT)
TOUCH_ROCK, TOUCH_BAG, TOUCH_CORPSE = 0, 1, 2          # BattlefieldTouchCommand.TOUCH_*
# Ручной сбор дропа (галка «Собирать дроп вручную перед выходом», для персонажей без пета-сигила) - как клиент
# (BFMouseController.touchCorpse) и мобильный бот (FarmBot.lootStep): труп с добычей - BattlefieldCorpse
# corpseCondition CORPSE_ACTIVE 2 (BattlefieldJoinReply.corpses, BattlefieldUpdateCorpse{action CREATE 1 / UPDATE 2 /
# REMOVE 3, corpse}); подойти и коснуться: есть linkedObstacleId и этот объект известен - BattlefieldTouchCommand
# {id объекта, type TOUCH_ROCK} (BFTouchCMD), иначе {id = corpseId, type TOUCH_CORPSE}. Окно добычи -
# LootingStateNotify{command OPEN 1 / CLOSE 2 / BET_UPDATED 3, corpseId, states}: «Взять» = LootingBetRequest
# {requestedBet ACCEPT 4} без index (все вещи, как кнопка acceptBtn DialogRate); бросить - LootingFinishedCommand.
CORPSE_ACTIVE = 2
CORPSE_CREATE, CORPSE_UPDATE, CORPSE_REMOVE = 1, 2, 3
LOOT_OPEN, LOOT_CLOSE = 1, 2
BET_ACCEPT = "LootingBet#4"
LOOT_NEAR = 45            # px до трупа - касаемся (мобильный бот)
LOOT_TOUCH_EVERY = 2.5
LOOT_TRIES = 3            # касаний на труп
LOOT_CORPSE_MAX = 20.0    # с на один труп, потом бросаем его
LOOT_ROOM_MAX = 90.0      # с на сбор в комнате
LOOT_DIALOG_MAX = 10.0    # окно добычи открыто дольше - закрываем (LootingFinishedCommand)

# CharClass -> базовый удар (CharClass.as) и дальний ли бой
BASE_ABILITY = {1: 20060100, 2: 20040100, 3: 20080100, 4: 20020300, 5: 20070100, 6: 20030100, 7: 20010100,
                8: 20050100}
RANGED = {1, 2, 3, 4, 5}

# Бой - как fight_bridge/pve_bridge старого бота (Overkings-bot-base bot.py, проверен в игре, 24.11 «переделай как
# в старом»): бьёмся, пока игра говорит «в бою» (UpdateWarstateNotify), с любым врагом комнаты, а не только с
# ближними; бой окончен, когда «вне боя» держится FIGHT_OVER_HOLD. «В бою», а бить некого FIGHT_EMPTY_MAX - не
# ждём, FIGHT_EMPTY_IGNORE не замечаем «в бою» и идём к камню.
FOCUS_RADIUS = 900        # цель дальше - сначала подбегаем, выбираем её ближе
REACH = {True: (520, 360), False: (150, 80)}   # дальний/ближний: с какого расстояния бьём, куда подходим
ROOM_MARGIN = 300         # граница комнаты: столько за камнем входа / камнем вперёд
CAST_GAP = 0.7            # с между нажатиями (FarmBot)
CAST_BUSY = 2.5           # персонаж в ударе - следующий не жмём, но не дольше стольких с после нажатия
FOCUS_EVERY = 0.6
MOVE_EVERY = 1.2
CAST_CHECK = 1.5          # нажали - столько ждём CastAbilityNotify
DUD_STRIKES = 2
DUD_PAUSE = 15.0
DEFAULT_CD = 60.0         # откат неизвестен - считаем таким (ранг навыка)
TARGET_STUCK = 20.0       # здоровье цели не меняется - пропускаем её
TARGET_SKIP = 60.0
FIGHT_OVER_HOLD = 1.0     # «вне боя» столько с подряд - бой окончен
FIGHT_EMPTY_MAX = 60.0    # «в бою», а целей нет столько с - бой бросаем
FIGHT_EMPTY_IGNORE = 30.0  # и столько с «в бою» не замечаем - идём к камню
CLEANUP_MAX = 120.0       # камень не пустил - добиваем оставшихся в комнате не дольше
GATHER_HP_LOW = 0.4       # «собрать всех»: здоровья меньше - деремся сразу
GATHER_STUCK = 6.0        # «собрать всех»: монстры не дают пройти столько с - деремся на месте
# Навыки с ограничением (старый бот, 2026-11-10): «Маска Дуэлянта» - раз за локацию; «Иллюзия Количества» призывает
# копию, пока она жива - второй раз не призвать: после нажатия пауза.
DUELLIST_MASK, QUANTITY_ILLUSION = 20052200, 20052100
ONCE_PER_LOCATION = {DUELLIST_MASK}
SUMMON_PAUSE = {QUANTITY_ILLUSION: 60.0}
# Роли умений всех классов (что когда жать) - ovk/skill_roles.py, по описаниям игры (25.11).
from .skill_roles import (HEAL, GUARD, BUFF, SUMMON, TOTEM, CONTROL, LOW, EXECUTE, ONCE, ROLES as SKILL_ROLE,  # noqa: E402
                          ROLE_ORDER, HEAL_AT, EXECUTE_AT, STRONG_K, COMBO_NEED, COMBO_GAIN, COMBO_SPEND,
                          NEEDS_STAT, STRENGTH_CLASSES, SUMMON_SLOT, SUMMON_SLOTS, blocked)
KNOWN_CD = {}
# Сигил в списке умений (JoinReply) - это предмет, его зовёт _sigil_step (ConsumeAbilityRequest); как умение
# (CastAbilityRequest) сервер его не начинает - 25.11 по 2 пустых нажатия за данж у обоих ботов.
SIGIL_STAT = 20091040
# Сколько умений «дают очки» копить перед комбинацией ассасина: с COMBO_NEED, пустое нажатие - +1 (до COMBO_MAX)
COMBO_MAX = 6
COMBO_LEARNED = [COMBO_NEED]
# Очки умений над панелью (энергия жизни дриады, очки комбинаций ассасина, ярость варвара...): копятся базовым
# ударом, умения их требуют и тратят (подсказка пользователя 25.11; клиент: MicroGameHandlers, GetAbilityInfoCmd).
#   сейчас - BoundedMicrogameNotify{value, maxValue, microgameStatName} (у мага - MageMicrogameNotify, у
#   волшебницы - руны: их не считаем);
#   цена умения - AbilityInfoCommand{abilityStatName} -> AbilityInfoReply{microgameStats{stats[Stat{key{statSubName},
#   value}]}}: MG_COUNT 84 - нужно, MG_POINTS_DECREMENT 80 - тратит, MG_POINTS_INCREMENT 79 - добавляет; value
#   x 0.001 (getStatValue).
MG_COUNT, MG_SPEND, MG_GAIN = 84, 80, 79
SUMMON_WHY_EVERY = 15.0   # с: в бою, пока места питомцев пустые, - в журнал, почему не зовём (и очки)
MG_CONFIRM = 4.0           # с: условно списали очки, сервер за это время не прислал - вернуть
MG_START_FULL = {3: 100}  # класс -> очков умений при входе в данж (дриада: «Энергия жизни 100/100»)
MG_WAIT = 10.0          # с после входа: ждём, пока сервер скажет очки умений, прежде чем звать питомцев
SLOT_HOLD = 8.0          # с после начала призыва: место питомца занято, пока он не появился на поле
MG_COST = {}              # stat -> {"need", "spend", "gain"} - на весь запуск (у персонажа слота они одни и те же)             # stat -> откат мс, как сказал сервер (CastAbilityNotify.cooldownTime) - на весь запуск
STONE_NEAR = 170          # по x до камня - касаемся
RUN_STEP = 450
RUN_AHEAD = 1500          # монстры впереди - на столько по x: бежим на их высоте
RUN_ZIGZAG_DY = 100       # зигзаг - на столько выше/ниже линии бега
FIELD_MID_Y = 369         # середина пола (старый бот по снимку), если по объектам не понять
TOUCH_WAIT = 10.0         # после касания - ждать переноса
TOUCH_TRIES = 4
NO_PROGRESS = 40.0        # нет боя и не приближаемся к камню столько секунд - сдаёмся
DUNGEON_MAX = 20 * 60.0
# Смерть (клиент: BFNotifyHandlers.death -> DeathStateCMD -> DialogResurrect): BattlefieldDeathNotify{respawnDelay
# мс, instantRespawnPrice, manualRespawn}. Через respawnDelay кнопка «Воскреснуть» шлёт на сервисный узел
# InstantRespawnCommand{money: 0, battlefieldKind} (платная «сейчас» - money = цена, её не жмём). Ответ -
# BattlefieldRespawnNotify{iam} - персонаж снова на поле боя.
RESPAWN_DEFAULT = 10.0    # с, если задержку не сказали
RESPAWN_MARGIN = 1.5
RESPAWN_WAIT = 30.0       # послали - столько ждём возрождения, потом повтор
RESPAWN_TRIES = 3
RESPAWN_MAX = 3           # смертей за данж; больше - бросаем данж (что-то не так: слишком сильные враги)


def _id(value):
    if isinstance(value, int):
        return value
    try:
        return int(str(value).rsplit("#", 1)[-1])
    except (TypeError, ValueError):
        return None


def _names():
    try:
        with open(DATA, encoding="utf-8") as f:
            return {int(k): v for k, v in json.load(f).items()}
    except (OSError, ValueError):
        return {}


def _names_ru():
    """Русские имена из реестра текстов игры (data/abilities_ru.json, tools/gen_ability_ru.py)."""
    try:
        with open(os.path.join(os.path.dirname(DATA), "abilities_ru.json"), encoding="utf-8") as f:
            return {int(k): v.get("name") for k, v in json.load(f).items() if isinstance(v, dict) and v.get("name")}
    except (OSError, ValueError):
        return {}


ABILITY_NAMES = _names()
ABILITY_NAMES.setdefault(20091040, "СИГИЛ (BOTTLE_SUMMON_HENCHMAN)")   # не ABILITY_*, а стат предмета-призыва
ABILITY_RU = _names_ru()
ABILITY_RU.setdefault(20091040, "Сигил")


def ability_name(stat):
    """Русское имя умения, как в игре; нет - константа ABILITY_*; совсем неизвестное - #номер."""
    sid = _id(stat)
    return ABILITY_RU.get(sid) or ABILITY_NAMES.get(sid, f"#{sid}")


# Какие умения бот видел у каждого класса - для выбора навыков в окне (вкладка «Герой», как «Взять из игры» старого
# бота). probe_login ставит путь; None - не записывать (тесты).
SKILLS_FILE = None


def load_skills(path=None):
    """{класс: {"chars": [имена], "skills": {id: имя}}} из SKILLS_FILE."""
    try:
        with open(path or SKILLS_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def remember_skills(clazz, char_name, stats, path=None):
    path = path or SKILLS_FILE
    if not path or clazz is None:
        return
    data = load_skills(path)
    entry = data.setdefault(str(clazz), {})
    chars = entry.setdefault("chars", [])
    skills = entry.setdefault("skills", {})
    changed = False
    if char_name and char_name not in chars:
        chars.append(char_name)
        changed = True
    for stat in stats:
        if stat is not None and str(stat) not in skills:
            skills[str(stat)] = ability_name(stat)
            changed = True
    if not changed:
        return
    with filelock.locked(path):   # файл общий для всех аккаунтов: не затираем чужие записи
        data = load_skills(path)   # читаем ещё раз под замком - вдруг другой бот успел дописать
        entry = data.setdefault(str(clazz), {})
        chars = entry.setdefault("chars", [])
        skills = entry.setdefault("skills", {})
        if char_name and char_name not in chars:
            chars.append(char_name)
        for stat in stats:
            if stat is not None and str(stat) not in skills:
                skills[str(stat)] = ability_name(stat)
        try:
            tmp = f"{path}.{os.getpid()}.tmp"   # общий для всех аккаунтов
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
            os.replace(tmp, path)
        except OSError:
            pass


class Unit:
    __slots__ = ("id", "x", "y", "hp", "mhp", "rel", "name", "level", "path", "offset", "vis", "boss", "summon",
                 "parent")

    def __init__(self, raw):
        self.id = int(raw.get("unitId"))
        self.x, self.y = float(raw.get("x") or 0), float(raw.get("y") or 0)
        self.hp, self.mhp = raw.get("currentHitPoints"), raw.get("maxHitPoints")
        self.rel = _id(raw.get("relation"))
        monster = raw.get("monster") if isinstance(raw.get("monster"), dict) else {}
        char = raw.get("character") if isinstance(raw.get("character"), dict) else {}
        self.name = monster.get("name") or char.get("name") or str(self.id)
        # внешность для картинки боя: VisualType монстра или класс персонажа (номера CharClass = VisualType)
        self.vis = _id(monster.get("visualClass")) if monster else _id(char.get("clazz"))
        self.level = raw.get("level")
        # MonsterLite: bossHitbar - босс; призванное существо - summonAbilityIconName (каким умением), parentId
        self.boss = bool(monster.get("bossHitbar"))
        self.summon = _id(monster.get("summonAbilityIconName")) if monster.get("summonAbilityIconName") else None
        self.parent = monster.get("parentId")
        self.path, self.offset = None, 0.0   # [(t, x, y)] в мс сервера; offset = сервер - локальное (мс)

    def pos(self, now_ms=None):
        """Где юнит сейчас: по пути UpdateCharPositionNotify с поправкой на время сервера."""
        if not self.path:
            return self.x, self.y
        t = (now_ms if now_ms is not None else time.monotonic() * 1000.0) + self.offset
        pts = self.path
        if t <= pts[0][0]:
            return pts[0][1], pts[0][2]
        for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
            if t <= t1:
                k = (t - t0) / (t1 - t0) if t1 > t0 else 1.0
                return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        return pts[-1][1], pts[-1][2]

    @property
    def alive(self):
        return self.hp is None or self.hp > 0


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


class Battle:
    """Проход данжа. svc - сервисное соединение (send), join - BattlefieldJoinReply, log - журнал,
    on_leaving() - вызывается, когда коснулись камня выхода (закрытие узла после этого - не обрыв)."""

    def __init__(self, svc, join, log=print, on_leaving=None, sigil=None, on_death=None, options=None):
        self.svc, self.log, self.on_leaving = svc, log, on_leaving
        # настройки окна (panel_settings.json): zigzag - бежать зигзагом, gather - «собрать всех и убить»,
        # skills - {класс: [id умений]} какие жать (пусто - все)
        options = options or {}
        self.zigzag = bool(options.get("zigzag"))
        self.gather = bool(options.get("gather"))
        self.loot_manual = bool(options.get("loot_manual"))
        self.prewalk_stone = None     # к какому камню уже идём заранее (пока сервер держит «в бою»)
        self._skills_opt = options.get("skills") or {}
        self._pets_opt = options.get("pets") or {}
        self.corpses = {}             # corpseId -> BattlefieldCorpse (трупы поля боя)
        self.loot_tries = {}          # corpseId -> касаний
        self.loot_given_up = set()
        self.loot_target = None       # (corpseId, с какого момента)
        self.loot_touch_at = 0.0
        self.loot_room = (None, 0.0)  # (комната, когда начали собирать)
        self.loot_dialog = None       # (corpseId, когда открылось окно добычи)
        self.loot_taken = 0           # трупов, где окно добычи открылось и мы «взяли»
        self.on_death = on_death      # вызывается на каждую смерть (статистика)
        self.kind = join.get("kind")  # BattlefieldKind - для InstantRespawnCommand
        self.deaths = 0
        self.respawn_at = None        # когда жать «Воскреснуть»
        self.respawn_sent = None
        self.respawn_seq = None
        self.respawn_tries = 0
        # сигил: (prototypeId, имя) предмета-призыва помощника, который сам собирает добычу; None - не призываем
        self.sigil = sigil
        self.sigil_done = False       # уже жали в этой локации (раз на локацию, как старый бот)
        self.sigil_seq = None
        self.sigil_used = 0
        iam = join.get("iam") or {}
        self.me = Unit(iam)
        char = iam.get("character") if isinstance(iam.get("character"), dict) else {}
        self.clazz = _id(char.get("clazz"))
        self.ranged = self.clazz in RANGED
        self.base = BASE_ABILITY.get(self.clazz)
        self.units = {}   # монстры и другие игроки приходят BattlefieldJoinNotify (в JoinReply их координат нет)
        self.obstacles = {}
        for ob in join.get("obstacles") or []:
            if isinstance(ob, dict) and ob.get("id") is not None:
                self.obstacles[int(ob["id"])] = ob
        for c in join.get("corpses") or []:
            self._corpse(c)
        self.abilities = {}           # stat id -> {for, cooldown, enabled}
        for stat in iam.get("abilities") or []:
            self.abilities.setdefault(_id(stat), {"for": None, "cooldown": KNOWN_CD.get(_id(stat)), "enabled": True})
        self.own = set(self.abilities)   # умения персонажа из JoinReply (чужой список - питомца - не берём)
        self.foreign_logged = False
        self.my_buffs = {}            # stat -> {id баффа} на мне сейчас (BuffNotify)
        self.buff_seen = set()        # для каких умений сервер присылал BuffNotify (значит, по ним можно ждать)
        self.pets_logged = set()
        for bf in iam.get("buffEffects") or []:
            self._buff(bf, True)
        self.ready_at = {}            # stat -> monotonic
        self.cast_sent = {}           # stat -> (monotonic отправки, персонаж был в ударе) - ждём START
        self.cast_at = {}             # stat -> когда жали последний раз (ранг: из равных - давно не жатый)
        self.dud = {}
        self.bench = {}
        self.casting_until = 0.0
        self.casting_stat = None      # что сейчас готовится (START с prepareTime)
        self.last_cast = self.last_focus = self.last_move = 0.0
        self.focus = (join.get("focusState") or {}).get("enemyTargetId")
        self.war = False
        self.pve_finished = False
        self.dead = False
        self.used_stones = set()
        self.touched_stones = set()   # камни, которыми нас перенесло (назад не ведут уже точно)
        self.arrival_marks = set()    # камни «входа» текущей комнаты (_mark_arrival) - при переходе снимаются
        self.touch = None             # (stone id, когда, откуда x, y) - ждём переноса
        self.touch_fails = 0
        self.fighting = False         # шёл бой (для FIGHT_OVER_HOLD)
        self.calm_since = None        # с какого момента «вне боя»
        self.empty_since = None       # «в бою», а целей нет - с какого момента
        self.war_ignore_until = 0.0   # до какого времени «в бою» не замечаем
        self.cleanup_until = 0.0      # камень не пустил - добиваем комнату до этого времени
        self.gathering = False
        self.gather_progress = (None, time.monotonic())   # (x, когда) - продвигаемся ли, ведя монстров
        self.runs = 0                 # команд бега - для зигзага
        self.target = None
        self.target_hp = None
        self.target_since = 0.0
        self.skip = {}
        self.progress = (None, time.monotonic())
        self.started = time.monotonic()
        self.state = "fight"          # fight / walk / touch / exited / dead / failed
        self.error = None
        self.rooms = 0
        self.kills = 0
        self.casts = {}
        self.leaving = False
        stones = [o for o in self.obstacles.values() if _id(o.get("role")) in STONE_ROLES]
        self.log(f"[бой] класс {char.get('clazz')} ({'дальний' if self.ranged else 'ближний'}), базовый удар "
                 f"{ability_name(self.base) if self.base else '?'}; камней перехода/выхода {len(stones)}: "
                 + ", ".join(f"{_id(o.get('role'))}@{o.get('x')},{o.get('y')}" for o in sorted(stones, key=lambda o: o.get('x') or 0)))
        self.log("[бой] умения персонажа (из JoinReply): "
                 + (", ".join(ability_name(s) for s in self.abilities) or "нет"))
        self.char_name = char.get("name")
        on = self._skills_opt.get(str(self.clazz)) if isinstance(self._skills_opt, dict) else None
        self.allowed = {int(s) for s in on or [] if str(s).lstrip("-").isdigit()} or None
        self.log("[бой] навыки: " + (", ".join(ability_name(s) for s in sorted(self.allowed)
                                               if not self.own or s in self.own)
                                     if self.allowed else "все")
                 + "; " + ("собираю всех и бью у камня" if self.gather else "бью по одному")
                 + (", бег зигзагом" if self.zigzag else "")
                 + (", дроп собираю вручную" if self.loot_manual else ""))
        # герои дриады из окна: первое место - выбранный (остальные из места не зовём), второе - волки или никто;
        # выбранные зовём, даже если в «Навыках» не отмечены
        self.pet_skip, self.pet_force = set(), set()
        po = self._pets_opt.get(str(self.clazz)) if isinstance(self._pets_opt, dict) else None
        if isinstance(po, dict):
            first = _id(po.get("first")) if po.get("first") else None
            if first in SUMMON_SLOTS[0] and (not self.own or first in self.own):
                self.pet_skip |= set(SUMMON_SLOTS[0]) - {first}
                self.pet_force.add(first)
            elif first:
                self.log(f"[бой] герой {ability_name(first)} не в колоде - первое место: любой")
            if po.get("second") is False:
                self.pet_skip |= set(SUMMON_SLOTS[1])
            else:
                self.pet_force |= set(SUMMON_SLOTS[1])
            self.log("[бой] герои: " + (ability_name(first) if first in self.pet_force else "любой") + " + "
                     + ("волки" if po.get("second") is not False else "второго не звать"))
        self.blocked = blocked(self.abilities, self.clazz)
        self.combo = 0                # умений «дают очки комбинаций» с последней комбинации (ассасин)
        self.slot_cast = {}           # место питомца -> когда сервер начал призыв в него
        self.presummoned = set()      # что звали до схватки (в журнал - по разу)
        self.saving_logged = set()    # на кого копили очки (в журнал - по разу)
        self.summon_why_at = 0.0
        self.mg = self.mg_max = None  # очки умений сейчас (BoundedMicrogameNotify); None - сервер не сказал
        if self.clazz in MG_START_FULL:
            # 25.11 (пользователь, снимок: «Энергия жизни 100 / 100» при входе): сервер шлёт очки только после
            # первой траты - до неё бот их «не знал» и тратил 100 на баффы вместо питомцев
            self.mg = self.mg_max = MG_START_FULL[self.clazz]
        self.mg_logged = False
        self.mg_pending = None        # (умение, сколько списали сами, когда) - пока сервер не подтвердил
        self.info_seq = {}            # seqId AbilityInfoCommand -> stat
        for stat in self.own:
            if stat not in MG_COST and stat != SIGIL_STAT and stat is not None:
                try:
                    seq = self._send({"_t": "AbilityInfoCommand", "abilityStatName": f"StatFirstName#{stat}"})
                except Exception as e:    # нет цены - жмём как раньше
                    self.log(f"[бой] не спросил цену умения {ability_name(stat)}: {e}")
                    break
                if seq is not None:
                    self.info_seq[seq] = stat
        if self.blocked:
            self.log("[бой] не жму: " + ", ".join(
                f"{ability_name(s)} ({'есть ' + ability_name(w[1]) if isinstance(w, tuple) else w})"
                for s, w in self.blocked.items()))
        self._remember()
        self._mark_arrival()   # камень входа рядом - назад

    def _remember(self):
        try:
            remember_skills(self.clazz, self.char_name,
                            [s for s, i in self.abilities.items() if s != self.base and i.get("for") != FOR_ALLY_ONLY
                             and (not self.own or s in self.own)])
        except Exception as e:   # список для окна - не повод ронять бой
            self.log(f"[бой] не записал список умений: {e}")

    # ---- входящие ----
    def feed(self, msg):
        if not isinstance(msg, dict):
            return
        t = msg.get("_t")
        handler = getattr(self, "_on_" + str(t), None)
        if handler:
            handler(msg)

    def _unit(self, uid):
        if uid is None:
            return None
        uid = int(uid)
        return self.me if uid == self.me.id else self.units.get(uid)

    def _on_BattlefieldJoinNotify(self, msg):
        raw = msg.get("unit") or {}
        if raw.get("unitId") is None:
            return
        u = Unit(raw)
        if u.id == self.me.id:
            self.me.x, self.me.y, self.me.hp, self.me.mhp = u.x, u.y, u.hp, u.mhp
            return
        self.units[u.id] = u

    def _on_BattlefieldLeaveNotify(self, msg):
        uid = msg.get("unitId")
        if uid is None:
            return
        uid = int(uid)
        if uid == self.me.id:
            if self.leaving:
                self._finish("exited", "вышли с поля боя через камень выхода")
            elif msg.get("leaveType") == LEAVE_DEATH:
                self._died(None, "BattlefieldLeaveNotify")
            else:
                self.log(f"[бой] сервер убрал моего юнита с поля (leaveType {msg.get('leaveType')})")
            return
        u = self.units.pop(uid, None)
        if u and msg.get("leaveType") == LEAVE_DEATH and u.rel != ALLY:
            self.kills += 1
            self.log(f"[бой] убит {u.name} (уровень {u.level}); всего {self.kills}")
        if uid == self.target:
            self.target = None

    def _on_UpdateCharPositionNotify(self, msg):
        u = self._unit(msg.get("sourceId"))
        if u is None:
            return
        nodes = [(float(n.get("t") or 0), float(n.get("x") or 0), float(n.get("y") or 0))
                 for n in msg.get("nodes") or [] if isinstance(n, dict)]
        if not nodes:
            return
        u.path = nodes
        u.offset = float(msg.get("serverTime") or nodes[0][0]) - time.monotonic() * 1000.0
        u.x, u.y = nodes[-1][1], nodes[-1][2]

    def _on_HitPointsNotify(self, msg):
        u = self._unit(msg.get("sourceId"))
        if u is not None:
            u.hp, u.mhp = msg.get("currentPoints"), msg.get("maxPoints")

    def _on_UpdateWarstateNotify(self, msg):
        if msg.get("sourceId") is not None and int(msg["sourceId"]) == self.me.id:
            if bool(msg.get("warstate")) != self.war:
                self.log(f"[бой] {'в бою' if msg.get('warstate') else 'вне боя'}")
            self.war = bool(msg.get("warstate"))

    def _on_PveFinishedNotify(self, msg):
        self.pve_finished = True
        self.log("[бой] сервер: все монстры локации побеждены (PveFinishedNotify)")

    def _on_BattlefieldAbilityTear(self, msg):
        if msg.get("unitId") is not None and int(msg["unitId"]) != self.me.id:
            return
        now = time.monotonic()
        rows = []
        stats = {_id(a.get("abilityStatName")) for a in msg.get("abilities") or []}
        if self.own and not (stats & self.own):
            # 25.11: у дриады пришёл список с одним ABILITY_WOLF_MELEE - это умения призванного волка, не наши
            if not self.foreign_logged:
                self.foreign_logged = True
                self.log("[бой] список умений не моего юнита (питомец?) - не беру: "
                         + ", ".join(ability_name(s) for s in stats))
            return
        for a in msg.get("abilities") or []:
            sid = _id(a.get("abilityStatName"))
            self.abilities[sid] = {"for": a.get("abilityFor"), "cooldown": a.get("cooldown"),
                                   "enabled": bool(a.get("enabled")), "level": a.get("level")}
            if a.get("cooldown"):
                KNOWN_CD[sid] = a.get("cooldown")
            if a.get("remainingCooldown"):
                self.ready_at[sid] = now + float(a["remainingCooldown"]) / 1000.0
            rows.append(f"{ability_name(sid)} (для {a.get('abilityFor')}, откат {a.get('cooldown')} мс, "
                        f"{'вкл' if a.get('enabled') else 'выкл'})")
        self.log(f"[бой] умения ({len(rows)}): " + "; ".join(rows))
        self._remember()

    def _on_AbilityStateNotify(self, msg):
        sid = _id(msg.get("abilityStatName"))
        if sid in self.abilities:
            self.abilities[sid]["enabled"] = bool(msg.get("enabled"))

    def _on_CastAbilityNotify(self, msg):
        if msg.get("sourceId") is None or int(msg["sourceId"]) != self.me.id:
            return
        sid, action, now = _id(msg.get("abilityType")), msg.get("action"), time.monotonic()
        self.cast_sent.pop(sid, None)
        self.dud.pop(sid, None)
        info = self.abilities.get(sid) or {}
        if action == START:
            self.casting_until = now + float(msg.get("prepareTime") or 0) / 1000.0
            self.casting_stat = sid
            real = msg.get("cooldownTime")
            if real and sid in self.abilities:
                if KNOWN_CD.get(sid) != real:
                    self.log(f"[бой] {ability_name(sid)}: откат {float(real) / 1000:.1f} с"
                             + (f", подготовка {float(msg['prepareTime']) / 1000:.1f} с"
                                if msg.get("prepareTime") else ""))
                KNOWN_CD[sid] = real
                info["cooldown"] = real
            cd = real or info.get("cooldown")
            if cd:
                self.ready_at[sid] = now + float(cd) / 1000.0
            if sid in self.abilities or not self.own:
                self.casts[sid] = self.casts.get(sid, 0) + 1
            if sid in COMBO_SPEND:
                self.combo = 0            # очки потрачены (сервер начал комбинацию)
            c = MG_COST.get(sid)
            if self.mg is not None and c and c.get("spend") and sid in self.own:
                # 25.11 14:29: сервер сообщает очки с задержкой - Защитник Леса начат, а бот ещё считал 100 и
                # через секунду нажал волков (80): призыв защитника сбился. Списываем сами - условно: сорвалось
                # (BREAK/FAIL) или сервер за MG_CONFIRM с не прислал очки - возвращаем (14:40: призыв на ходу
                # сорвался, сервер очков не тратил и молчал, а бот весь данж считал 20 из 100)
                spend = min(int(c["spend"]), self.mg)
                self.mg -= spend
                self.mg_pending = (sid, spend, now)
            if SUMMON_SLOT.get(sid) is not None:
                self.slot_cast[SUMMON_SLOT[sid]] = now   # питомец появится чуть позже - место уже занято
        elif action in (TERMINATE, BREAK):
            self.casting_until = 0.0
            if msg.get("cooldownTime"):
                self.ready_at[sid] = now + float(msg["cooldownTime"]) / 1000.0
        elif action == FAIL:
            self.casting_until = 0.0
            self.ready_at.pop(sid, None)
        if action in (BREAK, FAIL):
            if SUMMON_SLOT.get(sid) is not None:
                self.slot_cast.pop(SUMMON_SLOT[sid], None)   # призыв сорвался - место свободно
                self.log(f"[бой] {ability_name(sid)}: призыв сорвался ({'прерван' if action == BREAK else 'отказ'})")
            if self.mg_pending and self.mg_pending[0] == sid and action == FAIL:
                self._mg_refund("отказ сервера")
            # BREAK - не возвращаем сразу: 25.11 18:xx умение «прерывалось» ~40 раз в час (цель умерла, следующее
            # нажатие), а очки сервер всё равно списывал и присылал чуть позже - бот зря считал полную копилку.
            # Не пришло подтверждение за MG_CONFIRM - вернёт _mg_check

    def _on_AbilityInfoReply(self, msg):
        stat = self.info_seq.pop(msg.get("replyOn"), None)
        if stat is None:
            stat = _id(msg.get("abilityStatName"))
        if stat is None:
            return
        cost = {"need": 0, "spend": 0, "gain": 0}
        for st in ((msg.get("microgameStats") or {}).get("stats") or []):
            sub = _id((st.get("key") or {}).get("statSubName"))
            try:
                val = int(round(float(st.get("value") or 0) * 0.001))
            except (TypeError, ValueError):
                continue
            if sub == MG_COUNT:
                cost["need"] = val
            elif sub == MG_SPEND:
                cost["spend"] = val
            elif sub == MG_GAIN:
                cost["gain"] = val
        MG_COST[stat] = cost
        if not self.info_seq:
            rows = []
            for s in self.own:
                c = MG_COST.get(s)
                if not c or not any(c.values()):
                    continue
                rows.append(ability_name(s) + "".join(
                    f" {k} {c[key]}" for key, k in (("gain", "+"), ("need", "нужно"), ("spend", "тратит")) if c[key]))
            self.log("[бой] очки умений: " + ("; ".join(rows) if rows else "умения очков не требуют"))

    def _on_BoundedMicrogameNotify(self, msg):
        try:
            self.mg, self.mg_max = int(msg.get("value")), int(msg.get("maxValue") or 0)
        except (TypeError, ValueError):
            return
        self.mg_pending = None          # сервер сказал точно - условное списание больше не нужно

    def _mg_refund(self, why):
        """Условно списанные очки - назад (умение сорвалось или сервер так и не подтвердил трату)."""
        sid, spend, _at = self.mg_pending
        self.mg_pending = None
        if self.mg is not None:
            self.mg = min(self.mg + spend, self.mg_max or self.mg + spend)
        self.log(f"[бой] очки за {ability_name(sid)} не потрачены ({why}) - снова {self.mg}")

    def _mg_check(self, now):
        if self.mg_pending and now - self.mg_pending[2] > MG_CONFIRM:
            self._mg_refund("сервер не подтвердил")
        if not self.mg_logged:
            self.mg_logged = True
            self.log(f"[бой] очков умений сейчас {self.mg} из {self.mg_max}")

    def _summon_why(self, now):
        """Почему не зовём питомцев - для журнала (раз в SUMMON_WHY_EVERY с, пока какого-то места нет)."""
        rows = []
        pets = self._pets()
        for stat, info in self.abilities.items():
            if SKILL_ROLE.get(stat) != SUMMON or stat in self.pet_skip:
                continue
            slot = SUMMON_SLOT.get(stat)
            if any(p.summon == stat or (slot is not None and SUMMON_SLOT.get(p.summon) == slot) for p in pets):
                continue
            why = []
            if not info.get("enabled", True):
                why.append("выключено")
            if self.ready_at.get(stat, 0) > now:
                why.append(f"откат {self.ready_at[stat] - now:.0f} с")
            if self.bench.get(stat, 0) > now:
                why.append("отложено (сервер не начинал)")
            if stat in self.cast_sent:
                why.append("ждём ответ")
            if self.allowed is not None and stat not in self.allowed:
                why.append("не отмечено в окне")
            if slot is not None and now - self.slot_cast.get(slot, -1e9) < SLOT_HOLD:
                why.append("только что звали")
            if not self._affordable(stat):
                c = MG_COST.get(stat) or {}
                why.append(f"очков {self.mg} < {max(c.get('need', 0), c.get('spend', 0))}")
            rows.append(f"{ability_name(stat)}: {', '.join(why) or 'можно'}")
        return rows

    def _costs(self, stat):
        c = MG_COST.get(stat)
        return bool(c) and (c["need"] > 0 or c["spend"] > 0)

    def _affordable(self, stat):
        """Хватает ли очков умений. Не знаем очков или цены - да (как раньше)."""
        c = MG_COST.get(stat)
        if self.mg is None or not c:
            return True
        return self.mg >= max(c["need"], c["spend"])

    def _buff(self, bf, started):
        if not isinstance(bf, dict) or not bf.get("abilityStatName") or bf.get("debuff"):
            return
        sid = _id(bf.get("abilityStatName"))
        if sid not in self.abilities:
            return
        ids = self.my_buffs.setdefault(sid, set())
        if started:
            if sid not in self.buff_seen and SKILL_ROLE.get(sid) in (GUARD, BUFF):
                self.log(f"[бой] {ability_name(sid)}: бафф на мне - пока действует, не повторяю")
            self.buff_seen.add(sid)
            ids.add(bf.get("id"))
        else:
            ids.discard(bf.get("id"))

    def _on_BuffNotify(self, msg):
        """Бафф на юните: BuffNotify{buff BuffInfo{abilityStatName, id, debuff}, started, targetId}."""
        if msg.get("targetId") is None or int(msg["targetId"]) != self.me.id:
            return
        self._buff(msg.get("buff"), bool(msg.get("started")))

    def _on_CooldownNotify(self, msg):
        """Откат с основного узла (itemizer): CooldownInfo{abilityName, startTime, duration, currentTime}."""
        info = msg.get("cooldownInfo") or {}
        sid = _id(info.get("abilityName"))
        if sid is None:
            return
        try:
            left = float(info.get("startTime") or 0) + float(info.get("duration") or 0) \
                - float(info.get("currentTime") or 0)
        except (TypeError, ValueError):
            return
        self.ready_at[sid] = time.monotonic() + max(0.0, left) / 1000.0

    def _on_FocusStateNotify(self, msg):
        self.focus = (msg.get("state") or {}).get("enemyTargetId")

    def _on_ChangeRelationNotify(self, msg):
        u = self._unit(msg.get("targetId"))
        if u is not None:
            u.rel = _id(msg.get("relation"))

    def _on_BattlefieldDeathNotify(self, msg):
        self._died(msg.get("respawnDelay"), "BattlefieldDeathNotify")

    def _died(self, delay_ms, source):
        """Смерть: ждём задержку и жмём бесплатное воскрешение (как DialogResurrect клиента)."""
        if self.done:
            return
        if self.state == "dead_wait":
            if delay_ms is not None and self.respawn_sent is None:   # уточнение задержки после LeaveNotify
                self.respawn_at = time.monotonic() + float(delay_ms) / 1000.0 + RESPAWN_MARGIN
            return
        self.deaths += 1
        if self.on_death:
            self.on_death()
        if self.deaths > RESPAWN_MAX:
            return self._dead(f"персонаж погиб {self.deaths}-й раз в этом данже ({source}) - бросаю данж")
        wait = float(delay_ms) / 1000.0 if delay_ms is not None else RESPAWN_DEFAULT
        self.state = "dead_wait"
        self.respawn_at = time.monotonic() + wait + RESPAWN_MARGIN
        self.respawn_sent, self.respawn_seq, self.respawn_tries = None, None, 0
        self.touch, self.target, self.casting_until = None, None, 0.0
        self.cleanup_until, self.fighting, self.calm_since, self.empty_since = 0.0, False, None, None
        self.log(f"[бой] персонаж погиб ({source}), смерть {self.deaths}/{RESPAWN_MAX} - воскрешение через "
                 f"{wait + RESPAWN_MARGIN:.0f} с")

    def _respawn_step(self, now):
        if self.respawn_sent is not None and now - self.respawn_sent < RESPAWN_WAIT:
            return
        if now < (self.respawn_at or 0):
            return
        if self.respawn_tries >= RESPAWN_TRIES:
            return self._dead(f"воскрешение не прошло за {RESPAWN_TRIES} попытки")
        self.respawn_tries += 1
        self.respawn_sent = now
        self.respawn_seq = self._send({"_t": "InstantRespawnCommand", "money": 0,
                                       "battlefieldKind": self.kind or "BattlefieldKind#0"})
        self.log(f"[бой] воскрешаюсь (бесплатно), попытка {self.respawn_tries}/{RESPAWN_TRIES}")

    def _on_BattlefieldRespawnNotify(self, msg):
        iam = msg.get("iam") if isinstance(msg.get("iam"), dict) else None
        if iam and iam.get("unitId") is not None:
            self.me = Unit(iam)
        if self.state != "dead_wait":
            self.log("[бой] возрождение на поле боя")
            return
        self.state = "fight"
        self.respawn_at = self.respawn_sent = self.respawn_seq = None
        self.touch, self.target = None, None
        self.progress = (None, time.monotonic())
        self.sigil_done = False                    # помощник после смерти - заново
        # Воскресает в ТОЙ ЖЕ комнате (проверено пользователем 24.11): это не перенос, камни не перемечаем -
        # иначе камень вперёд рядом с местом смерти посчитали бы «ведущим назад» и застряли. Враги комнаты те же.
        self.log(f"[бой] воскрес в той же комнате: x={self.me.x:.0f}, здоровье {self.me.hp}/{self.me.mhp} - "
                 f"продолжаю")

    # ---- трупы и окно добычи (ручной сбор дропа) ----
    def _corpse(self, c, action=CORPSE_CREATE):
        if not isinstance(c, dict) or c.get("corpseId") is None:
            return
        cid = int(c["corpseId"])
        if action == CORPSE_REMOVE:
            self.corpses.pop(cid, None)
            return
        self.corpses[cid] = c

    def _on_BattlefieldUpdateCorpse(self, msg):
        self._corpse(msg.get("corpse"), msg.get("action"))

    def _on_LootingStateNotify(self, msg):
        cmd, cid = msg.get("command"), msg.get("corpseId")
        if cmd == LOOT_OPEN:
            self.loot_dialog = (cid, time.monotonic())
            n = len(msg.get("states") or {})
            # окно добычи открылось и у сбора, и если игрок сам кликнул - «Взять» всегда, как acceptLoot
            # мобильного бота (иначе окно висит LOOT_TIME_LIMIT и вещи пропадают)
            self._send({"_t": "LootingBetRequest", "requestedBet": BET_ACCEPT})
            self.loot_taken += 1
            self.log(f"[бой] добыча с трупа {cid}: вещей {n} - беру")
        elif cmd == LOOT_CLOSE:
            self.loot_dialog = None

    def _lootable(self, me_pos):
        """Трупы текущей комнаты с добычей, ближние первыми: [(расстояние, corpseId, x, y)]."""
        lo, hi = self._room(me_pos)
        out = []
        for cid, c in self.corpses.items():
            if _id(c.get("corpseCondition")) != CORPSE_ACTIVE or cid in self.loot_given_up:
                continue
            if c.get("unitId") is not None and int(c["unitId"]) == self.me.id:
                continue                                  # свой труп (после смерти)
            x, y = float(c.get("x") or 0), float(c.get("y") or 0)
            if lo <= x <= hi:
                out.append((dist(me_pos, (x, y)), cid, x, y))
        out.sort()
        return out

    def _loot_step(self, now, me_pos):
        """Перед камнем: подобрать дроп с трупов комнаты (FarmBot.lootStep). True - занят сбором."""
        if not self.loot_manual or self.touch or self.cleanup_until:
            return False
        if self.sigil and self.sigil_done:
            return False                                  # помощник призван - соберёт сам
        if self.loot_dialog is not None:
            if now - self.loot_dialog[1] < LOOT_DIALOG_MAX:
                return True                               # ждём, пока окно добычи закроется
            self._send({"_t": "LootingFinishedCommand"})
            self.log(f"[бой] окно добычи не закрылось за {LOOT_DIALOG_MAX:.0f} с - закрываю")
            self.loot_dialog = None
        if self.loot_room[0] != self.rooms:
            self.loot_room = (self.rooms, now)
        elif now - self.loot_room[1] > LOOT_ROOM_MAX:
            if self.loot_target is not None:
                self.log(f"[бой] сбор дропа дольше {LOOT_ROOM_MAX:.0f} с - иду дальше")
                self.loot_given_up.update(cid for _, cid, _, _ in self._lootable(me_pos))
                self.loot_target = None
            return False
        corpses = self._lootable(me_pos)
        if not corpses:
            if self.loot_target is not None:
                self.loot_target = None
                self.log("[бой] дроп в комнате собран")
            return False
        d, cid, x, y = corpses[0]
        if self.loot_target is None or self.loot_target[0] != cid:
            self.loot_target = (cid, now)
            self.state = "loot"
            name = self.corpses[cid].get("name") or cid
            self.log(f"[бой] собираю дроп: {name} (труп {cid}, {d:.0f} px, с добычей в комнате {len(corpses)})")
        if now - self.loot_target[1] > LOOT_CORPSE_MAX or self.loot_tries.get(cid, 0) >= LOOT_TRIES \
                and now - self.loot_touch_at > LOOT_TOUCH_EVERY * 2:
            self.loot_given_up.add(cid)
            self.loot_target = None
            self.log(f"[бой] труп {cid} не отдал добычу - пропускаю")
            return True
        self.progress = (None, now)                       # сбор - не «застряли у камня»
        if d > LOOT_NEAR:
            if now - self.last_move >= MOVE_EVERY:
                self.last_move = now
                self._send({"_t": "MoveCommand", "x": int(x), "y": int(y)})
            return True
        if now - self.loot_touch_at >= LOOT_TOUCH_EVERY and self.loot_tries.get(cid, 0) < LOOT_TRIES:
            self.loot_touch_at = now
            self.loot_tries[cid] = self.loot_tries.get(cid, 0) + 1
            link = self.corpses[cid].get("linkedObstacleId")
            if link is not None and int(link) in self.obstacles:
                self._send({"_t": "BattlefieldTouchCommand", "id": int(link), "type": TOUCH_ROCK})
            else:
                self._send({"_t": "BattlefieldTouchCommand", "id": cid, "type": TOUCH_CORPSE})
            self.log(f"[бой] касаюсь трупа {cid} ({d:.0f} px), попытка {self.loot_tries[cid]}/{LOOT_TRIES}")
        return True

    def _on_BattlefieldCloseNotify(self, msg):
        self.log(f"[бой] поле боя закрывается через {msg.get('closeDelay')} мс")

    def _on_CommandErrorReply(self, msg):
        self._refused(msg)

    def _on_CommandFailedReply(self, msg):
        self._refused(msg)

    def _refused(self, msg):
        if self.respawn_seq is not None and msg.get("replyOn") == self.respawn_seq:
            self.respawn_seq = None
            self.respawn_sent = time.monotonic() - RESPAWN_WAIT + 5.0    # повтор через 5 с
            self.log(f"[бой] воскрешение отклонено: {msg.get('errorCode') or msg.get('code') or msg.get('_t')}")
            return
        if self.sigil_seq is None or msg.get("replyOn") != self.sigil_seq:
            return
        self.sigil_seq = None
        why = msg.get("code") or msg.get("error") or msg.get("_t")
        # как старый бот (pve_bridge: sigil_done ставится до нажатия, на откате - не жмём): один раз на локацию,
        # отказ сервера (откат, нельзя здесь) - в этой локации больше не пробуем
        self.sigil_used = max(0, self.sigil_used - 1)
        self.log(f"[бой] сигил не принят ({why}) - в этой локации больше не призываем")

    # ---- решения ----
    def _send(self, packet):
        return self.svc.send(packet)

    def _sigil_step(self, now):
        """Призвать помощника (сигил) один раз на локацию, сразу при входе - как старый бот (pve_bridge:
        «if not sigil_done: sigil_done = True; _summon_sigil»). Отказ - в этой локации больше не жмём. После смерти
        - заново (старый бот после смерти выходил и при новом входе призывал снова).
        Команда - как у клиента (UseItemCmd -> ConsumeAbilityRequest на сервисный узел)."""
        if not self.sigil or self.sigil_done or now < self.casting_until:
            return False
        proto, name = self.sigil
        self.sigil_seq = self._send({"_t": "ConsumeAbilityRequest", "itemPrototypeId": float(proto),
                                     "forceSelf": True})
        self.sigil_done = True
        self.sigil_used += 1
        self.last_cast = now
        self.log(f"[бой] сигил «{name}» ({proto}) - призыв помощника, комната {self.rooms + 1}")
        return True

    def _dead(self, why):
        if not self.dead:
            self.dead = True
            self._finish("dead", why)

    def _finish(self, state, why):
        if self.state in ("exited", "dead", "failed"):
            return
        self.state = state
        self.error = why if state != "exited" else None
        used = ", ".join(f"{ability_name(k)} x{v}" for k, v in sorted(self.casts.items(), key=lambda kv: -kv[1]))
        self.log(f"[бой] ИТОГ: {why}; комнат {self.rooms}, убито {self.kills}, "
                 f"{time.monotonic() - self.started:.0f} с; умения: {used or 'нет'}")

    def closed(self):
        """Сервисный узел закрыл связь."""
        if self.leaving:
            self._finish("exited", "сервисный узел закрыт после камня выхода - данж пройден")
        else:
            self._finish("failed", "сервисный узел закрыл связь посреди данжа")

    @property
    def done(self):
        return self.state in ("exited", "dead", "failed")

    def _room(self, me_pos):
        """Границы текущей комнаты по x: от камня входа (последний камень позади камня вперёд) до камня вперёд.
        Юниты за ними - в других комнатах, туда не пробежать."""
        stones = [float(o.get("x") or 0) for o in self.obstacles.values() if _id(o.get("role")) in STONE_ROLES]
        ahead = self._stone_ahead(me_pos)
        hi = float(ahead.get("x") or 0) if ahead else None
        behind = [x for x in stones if (x < hi if hi is not None else x <= me_pos[0] + 150)]
        lo = max(behind) - ROOM_MARGIN if behind else -math.inf
        return lo, (hi + ROOM_MARGIN if hi is not None else math.inf)

    def _enemies(self, me_pos, now):
        """Все живые не-союзники комнаты (старый бот бил любого, о ком знает игра), ближние - первыми,
        нейтральные - в последнюю очередь. Кто совсем рядом - в списке, даже если за границей комнаты."""
        lo, hi = self._room(me_pos)
        out = []
        for u in self.units.values():
            if u.rel == ALLY or not u.alive or self.skip.get(u.id, 0) > now:
                continue
            p = u.pos()
            d = dist(me_pos, p)
            if lo <= p[0] <= hi or d <= FOCUS_RADIUS:
                out.append((d + (0 if u.rel == ENEMY else 2000), d, u))
        out.sort(key=lambda r: r[0])
        return out

    def _hp_share(self):
        return (self.me.hp / self.me.mhp) if self.me.hp is not None and self.me.mhp else 1.0

    def _gathering_now(self, now, me_pos):
        """«Собрать всех и убить»: в бою не останавливаемся - ведём монстров к камню, пока далеко до камня,
        здоровья хватает и монстры не перегородили дорогу (x не растёт GATHER_STUCK с)."""
        if not self.gather:
            return False
        stone = self._stone_ahead(me_pos)
        if stone is None or float(stone.get("x") or 0) - me_pos[0] <= STONE_NEAR:
            return False
        if self._hp_share() < GATHER_HP_LOW:
            return False
        return now - self.gather_progress[1] < GATHER_STUCK

    def tick(self):
        if self.done:
            return
        now = time.monotonic()
        if now - self.started > DUNGEON_MAX:
            return self._finish("failed", f"данж дольше {DUNGEON_MAX / 60:.0f} мин")
        if self.state == "dead_wait":
            return self._respawn_step(now)
        me_pos = self.me.pos()
        self._mg_check(now)
        if self.touch:
            return self._wait_touch(now, me_pos)
        if now - self.last_cast >= CAST_GAP and self._sigil_step(now):
            return
        if not self.cleanup_until and self._presummon(now, me_pos):
            return
        if not self.war and now < self.casting_until and SKILL_ROLE.get(self.casting_stat) == SUMMON:
            return     # 25.11 14:40: до схватки призыв готовится - не идём (на ходу Защитник Леса срывался)
        x0 = self.gather_progress[0]
        if x0 is None or me_pos[0] > x0 + 30:
            self.gather_progress = (me_pos[0], now)
        if self.cleanup_until:
            # камень не пустил - добиваем оставшихся в комнате (fight_bridge all_targets старого бота)
            enemies = self._enemies(me_pos, now) if now < self.cleanup_until else []
            if enemies:
                self.state = "fight"
                return self._fight(now, me_pos, enemies)
            self.log("[бой] " + ("комнату добили" if now < self.cleanup_until else
                                 f"добить комнату не вышло за {CLEANUP_MAX:.0f} с") + " - снова к камню")
            self.cleanup_until = 0.0
            self.target = None
        elif self.war and now >= self.war_ignore_until:
            self.calm_since = None
            if self._gathering_now(now, me_pos):
                if not self.gathering:
                    self.gathering = True
                    self.log("[бой] «в бою» - веду монстров за собой к камню, бой у камня")
                self.target = None
                return self._walk(now, me_pos)
            if self.gathering:
                self.gathering = False
                self.log(f"[бой] бьюсь (здоровье {self._hp_share():.0%})")
            enemies = self._enemies(me_pos, now)
            if not enemies:
                self.target = None
                self.empty_since = self.empty_since or now
                self._prewalk(now, me_pos)
                if now - self.empty_since > FIGHT_EMPTY_MAX:
                    self.log(f"[бой] игра говорит «в бою», а бить некого {FIGHT_EMPTY_MAX:.0f} с - иду дальше")
                    self.war_ignore_until = now + FIGHT_EMPTY_IGNORE
                    self.empty_since = None
                    self.fighting = False
                return
            self.empty_since = None
            if not self.fighting:
                self.fighting = True
                self.log(f"[бой] бой: врагов в комнате {len(enemies)}")
            self.state = "fight"
            self.progress = (None, now)
            return self._fight(now, me_pos, enemies)
        else:
            self.empty_since = None
            if self.fighting:
                self.calm_since = self.calm_since or now
                if now - self.calm_since < FIGHT_OVER_HOLD:
                    # 25.11: «вне боя» -> касание камня всегда ровно через FIGHT_OVER_HOLD (1 с на каждый камень,
                    # ~3 с на данж). Выжидаем, только если в комнате ещё видны враги (бой может вернуться);
                    # никого нет - бой окончен сразу
                    enemies = self._enemies(me_pos, now)
                    if enemies:
                        self._fight(now, me_pos, enemies)
                        return
                self.fighting, self.calm_since = False, None
                self.progress = (None, now)
                self.gather_progress = (None, now)
                self.log("[бой] бой окончен (вне боя)")
        self.gathering = False
        self.target = None
        if self._loot_step(now, me_pos):
            return
        self._walk(now, me_pos)

    def _fight(self, now, me_pos, enemies):
        cur = next((e for e in enemies if e[2].id == self.target and e[1] < FOCUS_RADIUS), None) or enemies[0]
        u, d = cur[2], cur[1]
        if u.id != self.target:
            self.target, self.target_hp, self.target_since = u.id, u.hp, now
            self.log(f"[бой] цель {u.name} (ур. {u.level}, здоровье {u.hp}/{u.mhp}, {d:.0f} px)")
        if u.hp != self.target_hp:
            self.target_hp, self.target_since = u.hp, now
        if now - self.target_since > TARGET_STUCK:
            self.log(f"[бой] у {u.name} здоровье не меняется {TARGET_STUCK:.0f} с - пропускаю на {TARGET_SKIP:.0f} с")
            self.skip[u.id] = now + TARGET_SKIP
            self.target = None
            return
        focused = self.focus is not None and int(self.focus) == u.id
        if not focused and d <= FOCUS_RADIUS and now - self.last_focus >= FOCUS_EVERY:
            self.last_focus = now
            self._send({"_t": "ChangeFocusCommand", "focus": "UnitFocus#0", "targetId": u.id})
        reach, approach = REACH[self.ranged]
        if d > reach:
            if now - self.last_move >= FOCUS_EVERY:
                self.last_move = now
                tx, ty = u.pos()
                k = max(0.0, (d - approach) / d)
                self._send({"_t": "MoveCommand", "x": int(me_pos[0] + (tx - me_pos[0]) * k),
                            "y": int(me_pos[1] + (ty - me_pos[1]) * k)})
            return
        if not focused or now - self.last_cast < CAST_GAP \
                or (now < self.casting_until and now - self.last_cast < CAST_BUSY):
            return
        if now - self.summon_why_at >= SUMMON_WHY_EVERY:
            self.summon_why_at = now
            rows = self._summon_why(now)
            if rows:
                self.log(f"[бой] очков {self.mg}/{self.mg_max}; без питомца: " + "; ".join(rows))
        self._check_duds(now)            # раньше _summoning: нажатие без ответа сервера должно истечь
        if self._summoning(now):
            return                       # призыв идёт - не сбиваем его другим нажатием
        stat = self._pick(now, u, enemies)
        if stat is None:
            return
        self._cast(stat, now)

    def _summoning(self, now):
        """Нажат призыв, а сервер ещё не ответил, или он начался и идёт подготовка."""
        if any(SKILL_ROLE.get(s) == SUMMON for s in self.cast_sent):
            return True
        return now < self.casting_until and SKILL_ROLE.get(self.casting_stat) == SUMMON

    def _presummon(self, now, me_pos):
        """До схватки («вне боя», а в комнате есть враги): позвать питомцев заранее - к бою они уже рядом. Цель
        призыву не нужна; очки и места питомцев - как в бою. True - нажали."""
        if self.war or now - self.last_cast < CAST_GAP or now < self.casting_until:
            return False
        if not any(SKILL_ROLE.get(s) == SUMMON for s in self.abilities):
            return False
        self._check_duds(now)
        # 25.11 (пользователь): грифон и волки нажаты через 1 с - второе нажатие сбило первый призыв, а очков
        # ещё не знали (на грифона их не хватало). Ждём: сервер сказал очки (если цены у умений есть), прошлое
        # нажатие кончилось (START + подготовка, FAIL или CAST_CHECK без ответа).
        if self.cast_sent:
            return False
        if self.mg is None and any(MG_COST.get(s) for s in self.abilities) and now - self.started < MG_WAIT:
            return False
        enemies = self._enemies(me_pos, now)
        if not enemies:
            return False
        stat = self._pick(now, None, enemies, roles=(SUMMON,))
        if stat is None:
            return False
        if stat not in self.presummoned:
            self.presummoned.add(stat)
            self.log(f"[бой] до схватки зову: {ability_name(stat)}")
        self._cast(stat, now)
        return True

    def _cast(self, stat, now):
        self.last_cast = now
        self.cast_at[stat] = now
        info = self.abilities.get(stat) or {}
        if stat in COMBO_GAIN:
            self.combo += 1
        if stat in ONCE_PER_LOCATION or SKILL_ROLE.get(stat) == ONCE:
            self.bench[stat] = math.inf                      # Battle - одна локация
            self.log(f"[бой] {ability_name(stat)} - раз за локацию")
        elif stat in SUMMON_PAUSE:
            self.bench[stat] = now + SUMMON_PAUSE[stat]
        else:
            self.cast_sent[stat] = (now, now < self.casting_until)
        self_cast = info.get("for") == FOR_ALLY
        self._send({"_t": "CastAbilityRequest", "abilityStatName": f"StatFirstName#{stat}", "forceSelf": self_cast})

    def _check_duds(self, now):
        """Нажали, а сервер не начал (CastAbilityNotify START) за CAST_CHECK. Персонаж был в ударе (до нажатия или
        после) - не в счёт; DUD_STRIKES пустых подряд - откладываем, каждый раз дольше (до 4 x DUD_PAUSE)."""
        for stat, (at, busy0) in list(self.cast_sent.items()):
            if now - at < CAST_CHECK:
                continue
            del self.cast_sent[stat]
            if busy0 or now < self.casting_until:
                continue
            if stat in COMBO_SPEND and COMBO_LEARNED[0] < COMBO_MAX and (self.mg is None or stat not in MG_COST):
                # очков комбинаций не хватило - в следующий раз копим больше (на весь запуск)
                COMBO_LEARNED[0] += 1
                self.log(f"[бой] {ability_name(stat)}: очков мало - жму после {COMBO_LEARNED[0]} умений с очками")
            self.dud[stat] = self.dud.get(stat, 0) + 1
            if self.dud[stat] >= DUD_STRIKES:
                wait = DUD_PAUSE * min(self.dud[stat] - DUD_STRIKES + 1, 4)
                self.bench[stat] = now + wait
                if self.dud[stat] in (DUD_STRIKES, DUD_STRIKES + 2):
                    self.log(f"[бой] {ability_name(stat)}: нажато, сервер не начал - откладываю на {wait:.0f} с")

    def _useless(self, stat):
        if stat in getattr(self, "blocked", {}):
            return True
        need = NEEDS_STAT.get(stat)
        return bool(need) and self.clazz is not None and self.clazz not in need[1]

    def _pets(self):
        """Мои призванные существа на поле: союзный монстр, вызванный умением (или хозяин - я)."""
        out = []
        for u in self.units.values():
            if u.rel != ALLY or not u.alive or (u.summon is None and u.parent is None):
                continue
            if SKILL_ROLE.get(u.summon) == TOTEM or u.summon == SIGIL_STAT:
                continue                 # 25.11: тотем и сигил - тоже «призванные» юниты, но не герои
            if u.parent is not None and int(u.parent) != self.me.id and u.summon not in self.abilities:
                continue
            out.append(u)
            if u.id not in self.pets_logged:
                self.pets_logged.add(u.id)
                self.log(f"[бой] питомец {u.name}" + (f" ({ability_name(u.summon)})" if u.summon else ""))
        return out

    def _strong(self, target, enemies):
        """Цель стоит оглушения: босс или здоровья заметно больше, чем у остальных в комнате."""
        if target is None:
            return False
        if target.boss:
            return True
        hps = [e[2].mhp for e in enemies or [] if e[2].mhp]
        return len(hps) >= 2 and bool(target.mhp) and target.mhp >= STRONG_K * (sum(hps) / len(hps))

    def _pick(self, now, target=None, enemies=None, roles=None):
        """Как старый бот: из готовых умений (и на врага, и баффы/маски на себя; кроме «только на другого
        союзника») и выбранных в окне - с самым долгим откатом, из равных - давно не жатое; нет - базовый удар.
        Умения с ролью (SKILL_ROLE, дриада): мало здоровья - сначала лечение и защита; бафф, который ещё действует,
        и призыв, чьё существо живо, не жмём; тотем - только при питомце; оглушение - на сильную цель; порядок:
        баффы/призывы, тотем, оглушение, остальное."""
        hp = self._hp_share()
        low = hp < HEAL_AT
        pets = None
        cands, saving = [], set()
        for stat, info in self.abilities.items():
            role = SKILL_ROLE.get(stat)
            # выключенный сервером призыв (у дриады - когда очков мало) не выкидываем сразу: ниже он - «копим»
            off = not info.get("enabled", True)
            if stat is None or stat == self.base or info.get("for") == FOR_ALLY_ONLY \
                    or (off and role != SUMMON) or self.ready_at.get(stat, 0) > now \
                    or self.bench.get(stat, 0) > now or stat in self.cast_sent or stat in self.pet_skip \
                    or (self.allowed is not None and stat not in self.allowed and stat not in self.pet_force) \
                    or (self.own and stat not in self.own) or self._useless(stat) or stat == SIGIL_STAT:
                continue
            if roles is not None and role not in roles:
                continue
            if role in (GUARD, BUFF) and self.my_buffs.get(stat):
                continue
            if role in (SUMMON, TOTEM):
                pets = self._pets() if pets is None else pets
                slot = SUMMON_SLOT.get(stat)
                if role == SUMMON and any(p.summon == stat or (slot is not None and SUMMON_SLOT.get(p.summon) == slot)
                                          for p in pets):
                    continue             # этот питомец (или другой из того же места) жив
                if role == SUMMON and slot is not None and now - self.slot_cast.get(slot, -1e9) < SLOT_HOLD:
                    continue             # только что призвали в это место
                if role == TOTEM and not pets:
                    continue
            if role == CONTROL and not (low or self._strong(target, enemies)):
                continue
            if role == LOW and not low:
                continue
            if role == EXECUTE and not (target is not None and target.hp is not None and target.mhp
                                        and target.hp < EXECUTE_AT * target.mhp):
                continue
            if stat in COMBO_SPEND and self.combo < COMBO_LEARNED[0] and (self.mg is None or stat not in MG_COST):
                continue                 # очков сервер не говорит - считаем сами (по умениям, что их дают)
            if off and self._affordable(stat) and self.mg is not None:
                continue                 # выключен не из-за очков (их хватает) - не копим на него, просто не жмём
            if off or not self._affordable(stat):
                if role == SUMMON:
                    saving.add(stat)     # питомца нет, призыв готов, а очков мало - копим на него
                continue
            order = ROLE_ORDER.get(role, 4)
            if low:
                order = 0 if role in (HEAL, GUARD) else order
            elif role == SUMMON and stat in SUMMON_SLOT:
                order = -1               # 25.11: место питомца дриады пустое, очков хватает - призыв раньше баффов
            cd = info.get("cooldown")
            rank = (-order, float(cd) / 1000.0 if cd is not None else DEFAULT_CD, -self.cast_at.get(stat, -1.0))
            cands.append((rank, stat, role))
        if saving and not low:
            # 25.11 (пользователь: «призвал только медведя без волков»): после медведя (50) оставалось 20 из 100
            # очков, и их тут же съедали Вспышка Жизни, баффы, тотем - на волков (80) не копилось никогда. Пока
            # копим на питомца - только базовый удар (первый навык колоды: он копит очки, пользователь 25.11) и
            # призывы, на которые очков уже хватает.
            cands = [c for c in cands if c[2] == SUMMON]
            if saving - self.saving_logged:
                self.saving_logged |= saving
                self.log("[бой] коплю очки на " + ", ".join(ability_name(s) for s in saving)
                         + (f" (сейчас {self.mg} из {self.mg_max})" if self.mg is not None else ""))
        if cands:
            return max(cands)[1]
        if self.base is None or roles is not None:
            return None
        info = self.abilities.get(self.base)
        if info is None:
            return self.base
        if info.get("enabled", True) and self.ready_at.get(self.base, 0) <= now \
                and self.bench.get(self.base, 0) <= now and self.base not in self.cast_sent:
            return self.base
        return None

    # ---- камни ----
    def _stone_ahead(self, me_pos):
        ahead = [o for oid, o in self.obstacles.items()
                 if _id(o.get("role")) in STONE_ROLES and oid not in self.used_stones
                 and float(o.get("x") or 0) > me_pos[0] - 150]
        if self.pve_finished:
            exits = [o for o in ahead if _id(o.get("role")) == EXIT_ONLY]
            ahead = exits or ahead
        return min(ahead, key=lambda o: float(o.get("x") or 0)) if ahead else None

    def _walk(self, now, me_pos):
        stone = self._stone_ahead(me_pos)
        if stone is None:
            if self.state != "walk":
                self.log("[бой] врагов рядом нет, камня впереди не вижу - жду")
                self.state = "walk"
            if now - self.progress[1] > NO_PROGRESS:
                self._finish("failed", "нет ни врагов, ни камня впереди")
            return
        sx, sy = float(stone.get("x") or 0), float(stone.get("y") or 0)
        if self.state != "walk":
            self.state = "walk"
            self.log(f"[бой] иду к камню {_id(stone.get('role'))} id={stone.get('id')} x={sx:.0f} (я x={me_pos[0]:.0f})")
        best = self.progress[0]
        gap = abs(sx - me_pos[0])
        if best is None or gap < best - 30:
            self.progress = (gap, now)
        elif now - self.progress[1] > NO_PROGRESS:
            return self._finish("failed", f"к камню не приближаемся {NO_PROGRESS:.0f} с")
        if gap > STONE_NEAR:
            if now - self.last_move >= MOVE_EVERY:
                self.last_move = now
                self.runs += 1
                x, y = self._run_point(me_pos, stone)
                self._send({"_t": "MoveCommand", "x": int(x), "y": int(y)})
            return
        # Сюда доходим только «вне боя» (бой - в tick; журнал 24.11: касание «в бою» сервер молча не принимает)
        # или когда «в бою» без целей не замечаем (FIGHT_EMPTY_IGNORE).
        role = _id(stone.get("role"))
        if role == EXIT_ONLY:
            self.leaving = True
            if self.on_leaving:
                self.on_leaving()
        self._send({"_t": "BattlefieldTouchCommand", "id": int(stone["id"]), "type": TOUCH_ROCK})
        self.touch = (int(stone["id"]), now, me_pos, (sx, sy), self.war)
        self.state = "touch"
        self.log(f"[бой] касаюсь камня {'ВЫХОДА' if role == EXIT_ONLY else 'перехода'} id={stone['id']}"
                 + (" (всё ещё «в бою»)" if self.war else ""))

    def _prewalk(self, now, me_pos):
        """Врагов в комнате нет, а сервер ещё держит «в бою» (журнал 24.11: ~6 с после последнего убийства) - идём к
        камню заранее, но не касаемся (касание «в бою» сервер молча не принимает): «вне боя» - и сразу касание.
        С ручным сбором дропа не идём - трупы позади, их сначала собрать."""
        if self.loot_manual:
            return
        stone = self._stone_ahead(me_pos)
        if stone is None:
            return
        sx = float(stone.get("x") or 0)
        if abs(sx - me_pos[0]) <= STONE_NEAR:
            return
        if self.prewalk_stone != stone.get("id"):
            self.prewalk_stone = stone.get("id")
            self.log(f"[бой] врагов не осталось, сервер ещё «в бою» - иду к камню заранее (x={sx:.0f})")
        if now - self.last_move >= MOVE_EVERY:
            self.last_move = now
            self.runs += 1
            x, y = self._run_point(me_pos, stone)
            self._send({"_t": "MoveCommand", "x": int(x), "y": int(y)})

    def _run_y(self, me_pos, stone):
        """Высота бега (_field_run_y старого бота): впереди видны монстры - медиана их высоты (пробегаем мимо них,
        чтобы пошли за нами); нет - середина между самым верхним и нижним объектом комнаты; иначе FIELD_MID_Y."""
        mx = me_pos[0]
        alive = [(u, u.pos()) for u in self.units.values() if u.alive]
        ahead = sorted(p[1] for u, p in alive if u.rel != ALLY and mx - 100 < p[0] < mx + RUN_AHEAD)
        if ahead:
            return ahead[len(ahead) // 2]
        lo_x, hi_x = mx - 2000, float(stone.get("x") or 0) + 500
        ys = [p[1] for _, p in alive if lo_x < p[0] < hi_x]
        ys += [float(o["y"]) for o in self.obstacles.values()
               if o.get("y") is not None and lo_x < float(o.get("x") or 0) < hi_x]
        if len(ys) >= 3 and max(ys) - min(ys) > 60:
            return (min(ys) + max(ys)) / 2
        return FIELD_MID_Y

    def _run_point(self, me_pos, stone):
        """Куда бежать (_bridge_run_point): у камня - к камню; иначе на RUN_STEP вперёд на высоте _run_y,
        с зигзагом ±RUN_ZIGZAG_DY через раз, если включён."""
        sx = float(stone.get("x") or 0)
        if sx - me_pos[0] <= RUN_STEP + 150:
            return sx - 120, float(stone.get("y") if stone.get("y") is not None else FIELD_MID_Y)
        y = self._run_y(me_pos, stone)
        if self.zigzag:
            y += RUN_ZIGZAG_DY if self.runs % 2 else -RUN_ZIGZAG_DY
        return me_pos[0] + RUN_STEP, y

    def _wait_touch(self, now, me_pos):
        sid, at, start, spos, in_war = self.touch
        if dist(me_pos, start) > 250 and dist(me_pos, spos) > 250:
            self.touch = None
            self.touch_fails = 0
            self.used_stones.add(sid)
            self.touched_stones.add(sid)
            self.rooms += 1
            self.progress = (None, now)
            self.state = "fight"
            self.log(f"[бой] перенесло: комната {self.rooms + 1}, я x={me_pos[0]:.0f}")
            self._mark_arrival()
            return
        if in_war and not self.war and now - at < TOUCH_WAIT:
            # касание ушло «в бою», бой кончился, а переноса нет - сразу повтор (не попытка-неудача)
            self.touch = None
            self.state = "walk"
            if self.leaving:
                self.leaving = False
            self.log(f"[бой] бой кончился после касания камня {sid} - касаюсь снова")
            return
        if now - at < TOUCH_WAIT:
            return
        self.touch = None
        self.touch_fails += 1
        self.state = "fight"
        if self.leaving:
            self.leaving = False
        self.log(f"[бой] камень {sid} не перенёс за {TOUCH_WAIT:.0f} с ({self.touch_fails}/{TOUCH_TRIES})")
        if self.touch_fails >= TOUCH_TRIES:
            return self._finish("failed", f"камень {sid} не пускает {TOUCH_TRIES} раза")
        left = self._enemies(me_pos, now)
        if left:
            # как старый бот: камень не пустил - в комнате остались монстры (не пошли за персонажем), добиваем
            self.cleanup_until = now + CLEANUP_MAX
            self.log(f"[бой] в комнате ещё {len(left)} - добиваю, потом снова к камню")

    def _mark_arrival(self):
        """Камень, у которого стоим после переноса/входа, ведёт назад - его не трогаем. Только камень сзади (или
        под ногами): после переноса персонаж справа от камня входа (7306 -> x=7350). Камень впереди - выход этой
        комнаты: 24.11 22:26 бот вернулся в данж у x=6890, счёл камень 7006 «входом», пошёл к 7306 за стеной и
        40 с стоял."""
        # Пометка - только для комнаты, где стоим: перешли в другую - прежнюю снимаем. 25.11 04:10 «Урочище
        # Витиану» (камни наоборот: вход у x=7360, выход 3396): при входе камень 7006 соседней комнаты сочли
        # «назад», после переноса в ту комнату он и был дорогой дальше - «камня впереди не вижу».
        self.used_stones -= self.arrival_marks - self.touched_stones
        self.arrival_marks = set()
        me_pos = self.me.pos()
        stones = [o for o in self.obstacles.values() if _id(o.get("role")) in STONE_ROLES
                  and float(o.get("x") or 0) - me_pos[0] < ARRIVAL_AHEAD]
        if not stones:
            return
        near = min(stones, key=lambda o: abs(float(o.get("x") or 0) - me_pos[0]))
        if abs(float(near.get("x") or 0) - me_pos[0]) < 400 and _id(near.get("role")) != EXIT_ONLY:
            self.used_stones.add(int(near["id"]))
            self.arrival_marks.add(int(near["id"]))

    def summary(self):
        me = self.me.pos()
        return (f"бой: {self.state}, я ({me[0]:.0f},{me[1]:.0f}) {self.me.hp}/{self.me.mhp}, "
                f"{'в бою' if self.war else 'вне боя'}, врагов видно "
                f"{sum(1 for u in self.units.values() if u.rel != ALLY and u.alive)}, цель {self.target}, "
                f"комнат {self.rooms}, убито {self.kills}"
                + (f", сигил ×{self.sigil_used}" if self.sigil else "")
                + (f", дроп с трупов ×{self.loot_taken}" if self.loot_manual else ""))
