"""Сумка и личный банк персонажа + правила постфарма - как в старом боте (Overkings-bot-base bot.py: _next_to_sell,
_next_to_deposit, use_items_by_bridge; item_rules.py).

Откуда данные (клиент: EnterWorld.as, ShowBankCMD.as, model/items/ItemsModel*):
- EnterWorldReply.inventoryState{bagsContainerId, equipmentContainerId, containers: [ContainerDiff]} - вся сумка при
  входе. Контейнер-«держатель сумок» (BAGS_HOLDER) содержит предметы-сумки, у каждой childContainerId - сама сумка.
- ContainersDiffNotify{diff: {containers: [ContainerDiff{containerId, capacity, changedSlots: [BaggedItem],
  clearedSlots: [bagOrder]}], deleted: [containerId]}} - изменения (и сумки, и банка).
- GetBankStateCommand -> GetBankStateReply{state: BankState{chestsContainerId, containers}} - банк (клиент шлёт при
  входе в банк). chestsContainerId - держатель сундуков банка, сундуки - его childContainerId.
- ResolveItemPrototypeReply{prototypes} - описания предметов (имя, цена продажи, ячейка, редкость, статы).

Признаки вещи - как bridgeBagItems моста старого бота (ItemPrototypeEntity / Item / ItemTransaction.accessDrop клиента).
"""
import json
import os
import re
import time

from . import filelock
from . import items as itemsmod
from .farm_stats import fmt_money   # noqa: F401 - для postfarm

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
SEEN_FILE = os.path.join(HERE, "items_seen.json")

# SlotType (dto/chars/SlotType.as)
SLOT_QUEST = 100001
SLOT_POTION = 100004
SLOT_JUNK = 100005
SLOT_ABILITY = 200000
SLOT_RECIPE = 200001
SLOT_COSTUME = 400001
SLOT_PROFILE_GIFT = 400002
CONSUMABLE_SLOTS = set(range(13, 29)) | {100000}     # «_consumable»: KNIFE..BLOOD и MONEY
NOT_GEAR_SLOTS = {100000, 100001, 100002, 100003, 100004, 100005, 100006, 100007, 100008, 200001, 200002, 400002}
# StatFirstName (dto/stats/StatFirstName.as)
ST_BINDING = 1002201          # ITEM_BINDING_TYPE_ID
ST_GUARDED = 1002303          # GUARDED_ITEM_CONTAINER (сумка, из которой не продают)
ST_POTION_TYPE = 1002401      # ITEM_POTION_TYPE_ID
ST_CHARMER_ID = 1002803
ST_LOTTERY = 4001002          # LOTTERY_DROP_RULE - сундук-лотерея (VIP-сундук)
ST_TELEPORT = (5000001, 5000002, 5000003, 5000004)   # свитки/камни телепорта
ST_BONUS_ITEM = 5000701
ST_SHARPENER_TYPE = 5000400   # SHARPENER_TYPE: заточка; 100/101 - усиление персонажа (тёмные кристаллы)
CHAR_SHARPENER_TYPES = {100, 101}   # SharpenerType.CHARACTER_TEMPORARY / CHARACTER_TEMPORARY_MINI
ST_PROPHECY_KIND = 5010010    # DIFFICULTY_ACTIVATOR_KIND_ID - пророчество (ovk/prophecy.py)
BIND_INVENTORY = 352          # ItemBindingType.INVENTORY
ELIXIR_TYPES = {1, 3, 4, 5, 7, 8, 9}                 # ItemPotionType: эликсиры (isElixir)
MONEY_PROTOTYPE = 1
FAMILY_INVENTORY = "ContainersFamily#10"
FAMILY_BANK = "ContainersFamily#20"

# Правила старого бота (bot.py 2168-2176), без изменений.
SHOP_KEEP_RE = re.compile(r"частиц|сигил|телепорт|ореолхалк|сундук|осколк|кристалл|эфир|ключ", re.I)
SHOP_MAX_RARITY = 6
BANK_KEEP_RE = re.compile(r"сигил|телепорт|эликсир|зелье|эфир|т[её]мн|ключ", re.I)
CHEST_RE = re.compile(r"сундук", re.I)
VIP_RE = re.compile(r"vip|вип", re.I)
CHEST_MIN_FREE = 3            # VIP-сундук открываем, только если в сумке столько свободно
BAG_FREE_MIN = 3              # свободно столько или меньше - сразу в магазин и банк

RULES = ("sell", "bank", "keep")
RULE_LABELS = {"auto": "Авто", "sell": "Продавать", "bank": "В банк", "keep": "Не трогать"}


def _id(value):
    if isinstance(value, str) and "#" in value:
        value = value.rsplit("#", 1)[1]
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _stats(container):
    return itemsmod.stats({"statOp": container}) if isinstance(container, dict) else {}


class Inventory:
    def __init__(self):
        self.containers = {}     # id -> {"capacity", "slots": {bagOrder: BaggedItem}}
        self.bags_holder = None
        self.bank_holder = None
        self.bank_known = False
        self.protos = {}         # prototypeId -> ItemPrototype

    # ---- разбор ----
    def feed(self, msg):
        if not isinstance(msg, dict):
            return
        t = msg.get("_t")
        try:
            if t == "EnterWorldReply" and isinstance(msg.get("inventoryState"), dict):
                st = msg["inventoryState"]
                self.bags_holder = _id(st.get("bagsContainerId"))
                for c in st.get("containers") or []:
                    self._apply(c, replace=True)
            elif t == "ContainersDiffNotify":
                diff = msg.get("diff") or {}
                for c in diff.get("containers") or []:
                    self._apply(c)
                for cid in diff.get("deleted") or []:
                    self.containers.pop(_id(cid), None)
            elif t == "ResolveItemPrototypeReply":
                for p in msg.get("prototypes") or []:
                    if isinstance(p, dict) and p.get("prototypeId") is not None:
                        self.protos[int(p["prototypeId"])] = p
            elif t == "GetBankStateReply" and isinstance(msg.get("state"), dict):
                st = msg["state"]
                self.bank_holder = _id(st.get("chestsContainerId"))
                for c in st.get("containers") or []:
                    self._apply(c, replace=True)
                self.bank_known = True
        except (TypeError, ValueError, KeyError):
            pass   # кривое сообщение - состояние не трогаем

    def _apply(self, c, replace=False):
        if not isinstance(c, dict) or c.get("containerId") is None:
            return
        cid = int(c["containerId"])
        box = self.containers.get(cid)
        if box is None or replace:
            box = self.containers[cid] = {"capacity": int(c.get("capacity") or 0), "slots": {}}
        elif c.get("capacity") is not None:
            box["capacity"] = int(c["capacity"])
        for order in c.get("clearedSlots") or []:
            box["slots"].pop(int(order), None)
        for it in c.get("changedSlots") or []:
            if not isinstance(it, dict) or it.get("itemId") is None:
                continue
            self._forget(int(it["itemId"]))       # вещь переложили - со старого места убрать
            if int(it.get("count") or 0) > 0:
                box["slots"][int(it.get("bagOrder") or 0)] = dict(it)

    def _forget(self, item_id):
        for box in self.containers.values():
            for order, it in list(box["slots"].items()):
                if int(it.get("itemId") or 0) == item_id:
                    del box["slots"][order]

    # ---- сумки ----
    def _children(self, holder):
        box = self.containers.get(holder) if holder is not None else None
        if not box:
            return []
        return [(int(it["childContainerId"]), it) for _, it in sorted(box["slots"].items())
                if it.get("childContainerId") is not None and int(it["childContainerId"]) in self.containers]

    def bags(self):
        return self._children(self.bags_holder)

    def bank_bags(self):
        return self._children(self.bank_holder)

    @staticmethod
    def _free_in(box):
        return max(0, int(box["capacity"]) - len(box["slots"]))

    def free(self):
        """Свободных мест в сумках; None - сумка ещё не пришла."""
        bags = self.bags()
        if not bags:
            return None
        return sum(self._free_in(self.containers[cid]) for cid, _ in bags)

    def capacity(self):
        """Всего мест в сумках; None - сумка ещё не пришла."""
        bags = self.bags()
        if not bags:
            return None
        return sum(int(self.containers[cid]["capacity"]) for cid, _ in bags)

    def bag_snapshot(self, max_rows=200):
        """Для окна («Фарм» -> «Инвентарь»): {"free", "capacity", "bags", "items": [[proto, имя, штук, iconId,
        редкость, охраняемая сумка]], "bank_free"} - вещи по порядку сумок и ячеек, как в игре."""
        bags = self.bags()
        if not bags:
            return None
        rows = []
        for cid, bag_item in bags:
            guarded = ST_GUARDED in self._all_stats(bag_item)
            for _order, it in sorted(self.containers[cid]["slots"].items()):
                pid = int(it.get("prototypeId") or 0)
                proto = self.protos.get(pid) or {}
                icon = proto.get("iconId")
                rows.append([pid, str(proto.get("name") or "").strip(), int(it.get("count") or 1),
                             int(icon) if icon else None, _id(proto.get("rarity")) or 0, guarded])
        return {"free": self.free(), "capacity": self.capacity(), "bags": len(bags), "items": rows[:max_rows],
                "count": len(rows), "bank_free": self.bank_free()}

    def bank_free(self):
        if not self.bank_known:
            return None
        return sum(self._free_in(self.containers[cid]) for cid, _ in self.bank_bags())

    def bank_target(self, exclude=()):
        """(сундук банка, свободная ячейка) - первый сундук со свободным местом (как мост старого бота).
        exclude - ячейки, куда уже отправили вещь, а изменение банка ещё не пришло."""
        for cid, _ in self.bank_bags():
            box = self.containers[cid]
            order = next((o for o in range(int(box["capacity"]))
                          if o not in box["slots"] and (cid, o) not in exclude), None)
            if order is not None:
                return cid, order
        return None

    def bank_stack(self, it, pending=None, skip=()):
        """(сундук, ячейка, сколько влезет) - пачка того же предмета в банке, где есть место (как клиент:
        StackableItemJoin - MoveItemsCommand в ячейку пачки, count = min(штук, maxInStack - в пачке)).
        pending {(сундук, ячейка): (было в пачке, доложили)} - отправили, а изменение банка ещё не пришло (пришло -
        в пачке уже не «было», тогда не учитываем). skip - ячейки, куда уже пробовали и не легло (21.12: тогда
        вещь уходит в свободную ячейку). None - пачки нет: класть в пустую ячейку."""
        if not it.get("stack") or not self.bank_known:
            return None
        cap = int((self.protos.get(int(it.get("proto") or 0)) or {}).get("maxInStack") or 1)
        for cid, _ in self.bank_bags():
            for order, b in sorted(self.containers[cid]["slots"].items()):
                if (cid, order) in skip:
                    continue
                if int(b.get("prototypeId") or 0) != int(it.get("proto") or 0):
                    continue
                have = int(b.get("count") or 1)
                was, added = (pending or {}).get((cid, order), (have, 0))
                room = cap - have - (added if was == have else 0)
                if room > 0:
                    return cid, order, min(int(it["count"]), room)
        return None

    def missing_protos(self, bank=False):
        bags = self.bags() + (self.bank_bags() if bank and self.bank_known else [])
        return sorted({int(it["prototypeId"]) for cid, _ in bags
                       for it in self.containers[cid]["slots"].values()} - set(self.protos))

    def bag_target(self, exclude=()):
        """(сумка, свободная ячейка) - куда положить вещь из банка (не в охраняемую сумку)."""
        for cid, bag_item in self.bags():
            if ST_GUARDED in self._all_stats(bag_item):
                continue
            box = self.containers[cid]
            order = next((o for o in range(int(box["capacity"]))
                          if o not in box["slots"] and (cid, o) not in exclude), None)
            if order is not None:
                return cid, order
        return None

    def bank_items(self):
        """Вещи в сундуках банка (как items(), только банк; пусто - банк ещё не открывали)."""
        if not self.bank_known:
            return []
        return [self.describe(it, cid, order) for cid, _ in self.bank_bags()
                for order, it in sorted(self.containers[cid]["slots"].items())]

    def items(self):
        """Вещи в сумках с признаками (как ответ "items" моста старого бота)."""
        out = []
        for cid, bag_item in self.bags():
            guarded = ST_GUARDED in self._all_stats(bag_item)
            for order, it in sorted(self.containers[cid]["slots"].items()):
                out.append(self.describe(it, cid, order, guarded))
        return out

    def stocks(self):
        """[(количество, статы)] вещей в сумках - для подсчёта пророчеств (ovk/prophecy.counts)."""
        return [(int(it.get("count") or 1), self._all_stats(it))
                for cid, _ in self.bags() for it in self.containers[cid]["slots"].values()]

    def _all_stats(self, it):
        proto = self.protos.get(int(it.get("prototypeId") or 0)) or {}
        return {**itemsmod.stats(proto), **_stats(it.get("stats"))}

    def describe(self, it, cid=None, order=None, guarded=False):
        pid = int(it.get("prototypeId") or 0)
        proto = self.protos.get(pid) or {}
        pst = itemsmod.stats(proto)
        ist = _stats(it.get("stats"))
        st = {**pst, **ist}
        slot = _id(proto.get("slotType"))
        potion_type = st.get(ST_POTION_TYPE)
        price = float(proto.get("sellPrice") or 0)
        d = {"id": int(it["itemId"]), "proto": pid, "count": int(it.get("count") or 1), "bag": cid, "order": order,
             "name": str(proto.get("name") or "").strip(), "known": bool(proto), "price": price, "slot": slot,
             "rarity": _id(proto.get("rarity")) or 0, "icon": proto.get("iconId"),
             "junk": slot == SLOT_JUNK, "consumable": slot in CONSUMABLE_SLOTS, "costume": slot == SLOT_COSTUME,
             "set": bool(proto.get("itemSetId")), "money": pid == MONEY_PROTOTYPE,
             "stack": int(proto.get("maxInStack") or 1) > 1 and pid != MONEY_PROTOTYPE,
             "potion": (potion_type is not None and slot == SLOT_POTION) or _id(potion_type) in ELIXIR_TYPES,
             "quest": slot == SLOT_QUEST, "ability": slot == SLOT_ABILITY, "recipe": slot == SLOT_RECIPE,
             "teleport": any(s in st for s in ST_TELEPORT), "charmed": ST_CHARMER_ID in ist,
             "lottery": ST_LOTTERY in pst, "profile_gift": slot == SLOT_PROFILE_GIFT,
             "char_sharpener": _id(st.get(ST_SHARPENER_TYPE)) in CHAR_SHARPENER_TYPES,
             "prophecy": ST_PROPHECY_KIND in st, "guarded": bool(guarded)}
        bound_inv = _id(st.get(ST_BINDING)) == BIND_INVENTORY
        # ItemTransaction.accessDrop(INVENTORY -> SHOP / PERSONAL_BANK) + Item.isEnableToSell
        d["sellable"] = d["known"] and not bound_inv and ST_BONUS_ITEM not in st and price > 0 and not guarded
        d["bankable"] = d["known"] and not bound_inv
        return d


# ---- правила (старый бот: _next_to_sell / _next_to_deposit / use_items_by_bridge) ----
def rule_for(rules, item):
    return (rules or {}).get((item.get("name") or "").strip())


def shop_would_take(it, rules=None, sell_chests=False, keep_fragments=False):
    """Магазин взял бы эту вещь? - тот же отбор, что в next_to_sell, для одной вещи.
    14.12: нужно банку, чтобы не уносить в банк то, что бот собирался продать (магазин иногда не доходит)."""
    name = it.get("name") or ""
    if not it.get("sellable") or not (it.get("price") or 0) > 0:
        return False
    if keep_fragments and FRAGMENT_RE.search(name) and rule_for(rules, it) != "sell":
        return False     # включён разбор «Фрагментов» в мастерской - не продаём их
    rule = rule_for(rules, it)
    if rule == "sell":
        return True      # пользователь сам выбрал «Продавать» - игра разрешает, значит продаём
    if rule:
        return False     # «В банк» / «Не трогать» - не продаём
    if it.get("quest") or it.get("money") or it.get("ability") or it.get("potion") or it.get("teleport") \
            or it.get("costume") or it.get("charmed") or it.get("set") or it.get("prophecy"):
        return False
    if it.get("profile_gift"):
        return False     # фоны и подарки профиля - в банк, не в магазин
    if sell_chests and CHEST_RE.search(name) and not VIP_RE.search(name):
        return True
    if it.get("stack") or SHOP_KEEP_RE.search(name):
        return False
    if it.get("junk"):
        return True
    if it.get("slot") and not it.get("consumable") and 0 < (it.get("rarity") or 0) <= SHOP_MAX_RARITY:
        return True
    return False


def next_to_sell(items, done, rules=None, sell_chests=False, keep_fragments=False):
    for it in items:
        if it["id"] in done:
            continue
        if shop_would_take(it, rules, sell_chests, keep_fragments):
            return it
    return None


def next_to_destroy(items, done, rules=None, refused=()):
    """Снаряжение, которое продать нельзя, - на удаление (DestroyItemCommand, клиент: DropItem «Выбросить»).
    25.11 (пользователь): магазин отказывает (CommandFailedReply) в части вещей - бот уносил их в банк и забивал его.
    Удаляем снаряжение до мифического включительно (как продажу), которое магазин отказался купить (refused) или
    которое игра не даёт продать (привязано); исключения - как у продажи; своё правило в окне - не трогаем;
    из охраняемой сумки - никогда.
    26.11 (пользователь): «если вещи, которые надо продать, не продаются - их надо просто удалить». Магазин в Утсале
    отказал во всех продажах - бот удалил снаряжение, а рецепты унёс в банк. Теперь всё, что бот нёс продавать и
    магазин не купил (refused), удаляется - и рецепты, и прочее; кроме вещей со своим правилом «В банк» / «Не трогать»."""
    for it in items:
        if it["id"] in done or not it.get("known") or it.get("guarded"):
            continue
        rule = rule_for(rules, it)
        refused_now = it["id"] in refused
        if rule and not (refused_now and rule == "sell"):
            continue     # своё правило («В банк» / «Не трогать», «Продавать» без отказа) - не удаляем
        # что не удаляем никогда, даже после отказа магазина (страховка: в магазин бот такое и не носит)
        if it.get("quest") or it.get("money") or it.get("ability") or it.get("potion") or it.get("teleport") \
                or it.get("costume") or it.get("charmed") or it.get("set") or it.get("prophecy") \
                or it.get("profile_gift") or it.get("lottery") or it.get("stack"):
            continue
        name = it.get("name") or ""
        if SHOP_KEEP_RE.search(name) or BANK_KEEP_RE.search(name):
            continue
        if refused_now:
            return it    # бот нёс продавать (рецепт, снаряжение, хлам), магазин не купил - удаляем
        if it.get("sellable") or it.get("recipe"):
            continue     # продаётся - удаляем только после отказа магазина (выше)
        if it.get("slot") and it.get("slot") not in NOT_GEAR_SLOTS and not it.get("consumable") \
                and 0 < (it.get("rarity") or 0) <= SHOP_MAX_RARITY:
            return it
    return None


def next_to_deposit(items, done, rules=None, keep_fragments=False, skip_sale=False, sale_except=()):
    """Что унести в банк. skip_sale - в постфарме включена продажа: вещь, которую магазин взял бы, в банк
    не несём. 14.12 (пользователь): магазин иногда не доходит («не дошёл до _srv_51: 15 ходов без
    продвижения»), и банк уносил всё подряд, включая то, что бот должен был продать. Такая вещь остаётся
    в сумке - продадим в следующий заход. sale_except - id вещей, которые всё-таки в банк: магазин отказал,
    а удаление выключено (иначе они висели бы в сумке вечно)."""
    for it in items:
        name = it.get("name") or ""
        if it["id"] in done or not it.get("bankable"):
            continue
        rule = rule_for(rules, it)
        if rule == "bank":
            return it
        if rule:
            continue
        if it.get("quest") or it.get("money") or it.get("ability") or it.get("potion") or it.get("teleport") \
                or it.get("junk") or it.get("consumable") or it.get("char_sharpener") or it.get("prophecy"):
            continue     # тёмные кристаллы - боту на усиление (старый бот: банк их не берёт); пророчества - на вход
        if CHEST_RE.search(name):
            if VIP_RE.search(name):
                continue   # VIP-сундуки остаются в сумке - их открываем
            return it
        if BANK_KEEP_RE.search(name):
            continue
        if skip_sale and it["id"] not in sale_except and shop_would_take(it, rules, keep_fragments=keep_fragments):
            continue     # вещь на продажу - в банк её не несём (магазин мог не дойти), продадим в следующий заход
        return it
    return None


FRAGMENT_RE = re.compile(r"^\s*фрагмент", re.I)


def is_fragment(it, rules=None):
    """«Фрагмент…» для разбора в мастерской; «Не трогать» в правилах предметов (белый список) - не разбираем."""
    return bool(FRAGMENT_RE.search(it.get("name") or "")) and rule_for(rules, it) != "keep"


def next_char_sharpener(items, done):
    """Тёмный кристалл (усиление персонажа) в сумке, ещё не тронутый."""
    return next((it for it in items if it["id"] not in done and it.get("char_sharpener") and it["count"] > 0), None)


def next_vip_chest(items, done, free):
    """VIP-сундук, который можно открыть сейчас (в сумке не меньше CHEST_MIN_FREE свободно)."""
    if free is None or free < CHEST_MIN_FREE:
        return None
    for it in items:
        name = it.get("name") or ""
        if it["id"] not in done and CHEST_RE.search(name) and VIP_RE.search(name):
            return it
    return None


def clean_rules(raw):
    if not isinstance(raw, dict):
        return {}
    return {str(k).strip(): v for k, v in raw.items() if str(k).strip() and v in RULES}


# ---- список предметов для окна «Предметы» (как items_seen.json старого бота) ----
CATEGORIES = (("resource", "Ресурсы"), ("potion", "Зелья"), ("prophecy", "Пророчества"), ("chest", "Сундуки"),
              ("crystal", "Кристаллы"), ("recipe", "Рецепты"), ("other", "Прочее"), ("gear", "Снаряжение"))
CATEGORY_RU = dict(CATEGORIES)


def category(name, flags):
    slot = flags.get("slot") or 0
    if re.search(r"пророчеств", name, re.I):
        return "prophecy"
    if re.search(r"сундук|ларец|шкатулк", name, re.I) or flags.get("lottery"):
        return "chest"
    if re.search(r"кристалл", name, re.I):
        return "crystal"
    if flags.get("recipe") or re.search(r"^рецепт", name, re.I):
        return "recipe"
    if slot in (SLOT_POTION, 100007) or flags.get("potion") or re.search(r"зель|эликсир|настой|снадоб", name, re.I):
        return "potion"
    if 300000 <= slot < 400000:
        return "resource"
    if not slot or slot in NOT_GEAR_SLOTS or flags.get("consumable"):
        return "other"
    return "gear"


FLAG_KEYS = ("sellable", "bankable", "price", "junk", "slot", "consumable", "rarity", "costume", "set", "stack",
             "potion", "quest", "teleport", "money", "ability", "charmed", "lottery", "recipe")


def load_seen(path=None):
    path = path or SEEN_FILE
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return {k: v for k, v in data.items() if isinstance(v, dict)} if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def remember(items, path=None):
    """Дописать вещи из сумки в items_seen.json (имя -> признаки, раздел). Новых - сколько.

    Файл общий для всех аккаунтов: читаем и пишем под коротким замком (ovk/filelock), чтобы 5 ботов
    не затирали записи друг друга. JSON пишем компактно - файл на четверть меньше и разбирается быстрее."""
    path = path or SEEN_FILE
    now, new = int(time.time()), 0
    with filelock.locked(path):
        seen = load_seen(path)
        for it in items:
            name = (it.get("name") or "").strip()
            if not name or not it.get("known"):
                continue
            rec = seen.get(name)
            if rec is None:
                rec = seen[name] = {"n": 0}
                new += 1
            rec["n"] = rec.get("n", 0) + 1
            rec["t"] = now
            rec["flags"] = {k: it.get(k) for k in FLAG_KEYS if it.get(k) not in (None, False, "", 0)}
            rec["cat"] = category(name, rec["flags"])
        try:
            tmp = f"{path}.{os.getpid()}.tmp"   # общий для всех аккаунтов
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(seen, f, ensure_ascii=False, separators=(",", ":"))
            os.replace(tmp, path)
        except OSError:
            pass
    return new
