"""Постфарм - как PostFarm старого бота (Overkings-bot-base bot.py: service_step / PostFarm.run): после зачистки
региона (или когда сумка почти полна) - починка, продажа в магазине, банк, VIP-сундуки.

Порядок клиента (декомпиляция):
- Починка: GetRepairAllPriceCommand -> GetRepairPriceReply{price}; цена > 0 и золота хватает -> RepairAllCommand
  (окно персонажа, «Починить всё» - работает где угодно, как у старого бота).
- Магазин/банк: дойти до точки `_srv_N` карты (каталог: maps[карта].shop / .bank) -> GetServiceInfo -> баннер с
  serviceType ShopType 102 / BANK 106 -> EnterServiceCommand -> ActiveServiceChangedNotify{serviceInfo} (клиент:
  ServiceManager.openService -> ShowShopCMD / ShowBankCMD).
- Продажа (SellItemCMD): SellItemCommand{itemId, count} -> SellItemReply{buyback}. Только в магазине.
- В банк (AddItemToPersonalBankCMD -> ChangeItemBagOrder): GetBankStateCommand -> GetBankStateReply{state};
  MoveItemsCommand{source: INVENTORY, target: PERSONAL_BANK, itemId, count, bagId: сундук банка, bagOrder: ячейка}.
- Выход: LeaveServiceCommand{serviceInstanceId} (клиент закрывает окно магазина/банка).
- VIP-сундук (UseItemCmd -> UseLotteryCMD): UseLotteryTicketCommand{itemId} -> UseLotteryTicketReply{result}.
  Открываем, пока в сумке >= 3 свободно; выпавшее снова в банк (до VIP_ROUNDS кругов, как старый бот).
- Тёмные кристаллы («Тёмный эфир» старого бота; клиент: UseItemCmd -> DialogSharpenChar -> «Усилить»):
  SharpenerFacade.trySharpenCharacter на основной узел - B2CInvokeMethodCommand{SYNC, GlobalMethodId{-1169923436,
  463080677}, arguments: [int текущий уровень, long prototypeId кристалла, int сколько]} -> B2CInvocationResult.
  Уровень - стат персонажа CHARACTER_TEMPORARY_SHARPNESS_LEVEL (state.World.sharp_level). На уровне 50 игра
  разрешает только если до конца усиления меньше 75 ч. Кристаллы тратим до магазина и после VIP-сундуков (из них
  падают кристаллы), как старый бот.
- Разбор «Фрагментов» в мастерской (опция "frags"; клиент: ShowCraftCMD / CraftView «Разобрать» /
  DialogCraftDisassemble). Все вызовы - CraftFacade на основной узел, B2CInvokeMethodCommand{SYNC,
  GlobalMethodId{1462109312, ...}}: getCraftPoints (-89728842) -> int ремесленных очков (можно где угодно);
  в мастерской (ServiceType WORKSHOP 116) getDisassemblableItems (-965401440) -> DisassemblableConfig{items:
  [{itemId, disassembleCost, minimalSkill, professionSkill}]}, disassemble (2005175082, [long itemId]) ->
  DisassembleResult{craftPoints, gainedItems{value: [PrototypeQuantity]}, mailedItems}. Очков хватает на
  FRAG_PER_VISIT (2 x 50 = 100, копятся 1 очко / 15 мин - раз в ~25 ч) - идём; «Фрагментов» в сумке мало - сначала
  банк (MoveItemsCommand BANK -> INVENTORY). Где мастерская на карте - в данных точек её нет: спрашиваем
  GetServiceInfo по точкам карты (так клиент заполняет подсказку при наведении на точку), найденное - workshops.json.
  «Не трогать» в правилах предметов = белый список, такие не разбираем; пока разбор включён, «Фрагменты» не продаём.
"""
import json
import os
import time

from . import inventory as inv_mod
from . import passages, service
from .proto_rt import prim

SHARPEN_METHOD = {"_t": "GlobalMethodId", "interfaceId": -1169923436, "methodId": 463080677}
CRAFT_IFACE = 1462109312
CRAFT_POINTS_METHOD = {"_t": "GlobalMethodId", "interfaceId": CRAFT_IFACE, "methodId": -89728842}
DIS_LIST_METHOD = {"_t": "GlobalMethodId", "interfaceId": CRAFT_IFACE, "methodId": -965401440}
DISASSEMBLE_METHOD = {"_t": "GlobalMethodId", "interfaceId": CRAFT_IFACE, "methodId": 2005175082}
WORKSHOP = "ServiceType#116"
FRAG_PER_VISIT = 2
FRAG_COST = 50                 # ремесленных очков за разбор, пока мастерская не сказала точнее
DIS_PAUSE = 1.5
SCAN_PAUSE = 0.3               # между вопросами о точках карты
SCAN_MAX = 120
import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
WORKSHOPS_FILE = os.path.join(HERE, "workshops.json")   # {карта: [точки мастерских]} - общий для аккаунтов
KIND_RU = {"shop": ("магазин", "магазина"), "bank": ("банк", "банка"), "bank_take": ("банк", "банка"),
           "workshop": ("мастерскую", "мастерской")}
KIND_SERVICE = {"shop": "ServiceType#102", "bank": "ServiceType#106", "bank_take": "ServiceType#106",
                "workshop": WORKSHOP}
SHARP_MAX_LEVEL = 50                              # ClientGameConstants.MAX_LEGAL_LEVEL
SHARP_FULL_MS = 356400000 - 86400000              # TEMP_CHARACTER_SHARPNESS_MAX_DURATION - NEXT_DURATION_ADD
SHARPEN_PAUSE = 1.5

SHOP = "ServiceType#102"
BANK = "ServiceType#106"
STEP_TIMEOUT = 20.0
VISIT_TIMEOUT = 300.0      # SERVICE_TIMEOUT старого бота - 5 мин на визит
SELL_PAUSE = 0.7           # между продажами (как клиент - по одной вещи)
BANK_PAUSE = 0.9
VIP_PAUSE = 1.5
VIP_ROUNDS = 5
WALK_TRIES = 15

def map_points(map_id, kind):
    if kind == "workshop":
        return list(load_workshops().get(str(map_id)) or [])
    from . import targets
    catalog = (targets._load("dungeon_catalog.json", {}) or {}).get("maps", {}).get(str(map_id)) or {}
    return list(catalog.get("bank" if kind == "bank_take" else kind) or [])


def load_workshops(path=None):
    try:
        with open(path or WORKSHOPS_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_workshops(map_id, points, path=None):
    path = path or WORKSHOPS_FILE
    data = load_workshops(path)
    data[str(map_id)] = list(points)
    try:
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)
    except OSError:
        pass


def scan_candidates(graph, map_id):
    """Точки карты, где может быть мастерская: все точки сервисов, кроме тех, где по собранным данным только
    подземелья (101) или порталы (105) - их на карте большинство."""
    if graph is None:
        return []
    try:
        with open(os.path.join(HERE, "data", "discovered_services.json"), encoding="utf-8") as f:
            known = json.load(f).get(str(map_id)) or []
    except (OSError, ValueError, AttributeError):
        known = []
    types = {}
    for r in known:
        if isinstance(r, dict) and r.get("service_point"):
            types.setdefault(r["service_point"], set()).add(r.get("service_type"))
    return [p for p in sorted(graph.services, key=lambda s: int(s.rsplit("_", 1)[-1]) if s.rsplit("_", 1)[-1].isdigit()
                              else 0)
            if not (types.get(p) and types[p] <= {101, 105})]


def _num(v):
    """Число из ответа B2C (примитив приходит как есть или {"v"/"value": n}); None - не число."""
    if isinstance(v, dict):
        v = v.get("v", v.get("value"))
    try:
        return None if v is None or isinstance(v, bool) else int(v)
    except (TypeError, ValueError):
        return None


def b2c(method, args=()):
    return {"_t": "B2CInvokeMethodCommand", "type": service.SYNC, "methodId": dict(method), "arguments": list(args)}


class PostFarm:
    """feed(msg) - сообщения основного узла (True - наше), tick() - раз в цикл. done - закончил.

    opts: {"sell", "bank", "vip", "crystals"} - что делать; rules - правила предметов (имя -> sell/bank/keep).
    gold() -> сколько денег (для починки) или None - не знаем (тогда чиним, сервер сам откажет)."""

    def __init__(self, user, world, inv, opts=("sell", "bank", "vip"), rules=None, log=print, reason="",
                 gold=None, repair=True, on_sold=None, on_bank=None, on_vip=None, on_crystals=None, on_bank_visit=None):
        self.user, self.world, self.inv, self.log = user, world, inv, log
        self.opts = set(opts)
        self.rules = inv_mod.clean_rules(rules)
        self.reason = reason
        self.gold = gold
        self.repair = repair
        self.on_sold, self.on_bank, self.on_vip, self.on_crystals = on_sold, on_bank, on_vip, on_crystals
        self.on_bank_visit = on_bank_visit
        self.crystal_done = set()
        self.crystals_used = 0
        self.plan = []           # шаги по очереди
        self.state = "idle"
        self.step = None
        self.waiting = {}
        self.deadline = None
        self.visit_end = None
        self.pause_until = 0.0
        self.kind = None         # "shop" / "bank" - текущий визит
        self.points = []         # точки визита, по близости
        self.point = None
        self.walk_tries = 0
        self.walk_left = None
        self.sub = None          # ovk/travel.Travel(goal=...) - проход через переход карты к точке визита
        self.low_logged = 0.0
        self.banner = None
        self.instance = None     # serviceInstanceId открытого сервиса - для LeaveServiceCommand
        self.inside = False
        self.done_ids = set()
        self.bank_used = set()
        self.bank_pending = {}     # {(сундук, ячейка): штук} - доложили в пачку банка, изменение ещё не пришло
        self.bank_bad = set()      # ячейки банка, куда доложить не получилось - туда больше не пробуем (21.12)
        self.bank_flat = set()     # вещи, которые не легли в пачку - сразу в свободную ячейку банка (21.12)
        self.bank_last = None      # последняя отправка в пачку: {"id", "count", "stack"} - чтобы проверить, легло ли
        self.refused = set()       # вещи, которые магазин отказался купить (на удаление, если оно включено)
        self.destroy_done = set()
        self.destroyed = 0
        self.on_destroy = None
        self.vip_round = 0
        self.vip_opened = 0
        self.sold = self.sold_money = self.deposited = 0
        self.error = None
        # разбор «Фрагментов» (frags)
        self.craft_points = None
        self.frag_cost = FRAG_COST
        self.take_need = 0         # сколько «Фрагментов» взять из банка
        self.dis_queue = []        # [(вещь, цена в очках)] - что разбираем в мастерской
        self.disassembled = 0
        self.dis_done = 0          # разобрано за этот визит
        self.scan = []            # точки карты, о которых ещё спросить (ищем мастерскую)
        self.scan_found = []
        self.scan_point = None

    # ---- общий ход ----
    def start(self):
        self.log("[сумка] постфарм" + (f" ({self.reason})" if self.reason else "") + f": свободно в сумке "
                 f"{self._free_text()}")
        crystals = ["crystals"] if "crystals" in self.opts else []
        # разбор «Фрагментов» - до магазина и банка (иначе их унесёт в банк, а из банка придётся забирать)
        crystals += ["frag_check"] if "frags" in self.opts else []
        self.plan = ["resolve"] + (["repair"] if self.repair else []) + crystals \
            + (["shop"] if "sell" in self.opts else []) + (["destroy"] if "destroy" in self.opts else []) \
            + (["bank"] if "bank" in self.opts else []) \
            + (["vip"] if "vip" in self.opts else [])
        self._next()

    def _free_text(self):
        free = self.inv.free()
        return "?" if free is None else str(free)

    def _next(self):
        self.waiting, self.deadline, self.step = {}, None, None
        if self.inside:
            return self._leave()
        if not self.plan:
            self.state = "done"
            self.log(f"[сумка] постфарм готов: продано {self.sold}" +
                     (f" (~{inv_mod.fmt_money(self.sold_money)})" if self.sold_money else "")
                     + (f", удалено {self.destroyed}" if self.destroyed else "")
                     + f", в банк {self.deposited}, VIP-сундуков {self.vip_opened}"
                     + (f", тёмных кристаллов {self.crystals_used}" if self.crystals_used else "")
                     + (f", разобрано «Фрагментов» {self.disassembled}" if self.disassembled else "")
                     + f"; свободно {self._free_text()}")
            return
        self.state = self.plan.pop(0)
        getattr(self, "_start_" + self.state)()

    def _send(self, msg, what):
        seq = self.user.send(msg)
        self.waiting[seq] = what
        self.deadline = time.monotonic() + STEP_TIMEOUT
        return seq

    def abort(self):
        """Стоп: если внутри магазина/банка - выйти, остальное бросить."""
        self.plan = []
        if self.inside:
            self._leave()
        elif self.state != "done":
            self.state = "done"

    @property
    def done(self):
        return self.state == "done"

    # ---- описания предметов ----
    def _start_resolve(self):
        missing = self.inv.missing_protos()
        if not missing:
            return self._next()
        self._send({"_t": "ResolveItemPrototypeCommand", "prototypes": missing}, "resolve")

    # ---- починка ----
    def _start_repair(self):
        self._send({"_t": "GetRepairAllPriceCommand"}, "repair_price")

    # ---- магазин / банк ----
    def _start_shop(self):
        items = self.inv.items()
        inv_mod.remember(items)
        if inv_mod.next_to_sell(items, self.done_ids, self.rules, keep_fragments="frags" in self.opts) is None:
            self.log("[сумка] продавать нечего")
            return self._next()
        self._visit("shop")

    def _start_destroy(self):
        """Удаление непродаваемого снаряжения - где угодно, без сервиса (как «Выбросить» в сумке клиента)."""
        self.state = "destroying"
        self.destroy_done = set()
        self._destroy_next(first=True)

    def _destroy_next(self, first=False):
        it = inv_mod.next_to_destroy(self.inv.items(), self.destroy_done, self.rules, self.refused)
        if it is None:
            if not first and self.destroyed:
                self.log(f"[сумка] удалено непродаваемых вещей: {self.destroyed}")
            return self._next()
        self.destroy_done.add(it["id"])
        self.step = it
        self.state = "destroying"
        self._send({"_t": "DestroyItemCommand", "itemId": it["id"]}, "destroy")

    def _sale_except(self):
        """Кого всё-таки можно в банк, хотя он «на продажу»: магазин отказал, а удаление выключено -
        иначе такие вещи висели бы в сумке вечно и забили бы её."""
        return () if "destroy" in self.opts else tuple(self.refused)

    def _start_bank(self):
        items = self.inv.items()
        keep_frags, selling = "frags" in self.opts, "sell" in self.opts
        if selling:
            # 14.12 (пользователь): вещи на продажу в банк не несём - магазин мог не дойти, продадим в следующий заход
            left = [it for it in items if it["id"] not in self.done_ids and it["id"] not in self._sale_except()
                    and inv_mod.shop_would_take(it, self.rules, keep_fragments=keep_frags)]
            if left:
                self.log(f"[сумка] на продажу в сумке: {len(left)} - в банк не несу")
        if inv_mod.next_to_deposit(items, self.done_ids, self.rules, keep_fragments=keep_frags,
                                   skip_sale=selling, sale_except=self._sale_except()) is None:
            self.log("[сумка] в банк класть нечего")
            return self._next()
        self._visit("bank")

    def _visit(self, kind, pts=None):
        self.kind = kind
        self.done_ids = set()
        self.bank_used = set()
        self.bank_pending = {}
        pts = map_points(self.world.map_id, kind) if pts is None else pts
        graph = self.world.graph
        node = self.world.map_node
        ranked = []
        for p in pts:
            nodes = (graph.services.get(p) or {}).get("nodes") if graph else None
            if not nodes:
                continue
            if node in nodes:
                ranked.append((0.0, p))
                continue
            cost = passages.cost(graph, self.world.map_id, node, nodes)   # и за переходом карты
            if cost is not None:
                ranked.append((cost, p))
        self.points = [p for _, p in sorted(ranked)]
        if not self.points:
            self.log(f"[сумка] на карте {self.world.map_id} нет {KIND_RU[kind][1]} - пропускаю")
            return self._next()
        self.visit_end = time.monotonic() + VISIT_TIMEOUT
        self._go(self.points.pop(0))

    def _go(self, point):
        self.point, self.walk_tries, self.walk_left, self.deadline = point, 0, None, None
        self.state = "walk"
        self._walk()

    def _point_nodes(self):
        graph = self.world.graph
        return ((graph.services.get(self.point) or {}).get("nodes") or []) if graph and self.point else []

    def _walk(self):
        graph, node = self.world.graph, self.world.map_node
        nodes = self._point_nodes()
        if node in nodes:
            self.state = "info"
            self._send(service.get_service_info(self.world.map_id, self.point), "info")
            return
        if self.world.moving:
            return
        path = graph.path_to_any(node, nodes) if graph else None
        if path is None:
            if graph is not None and passages.first_pass(graph, self.world.map_id, node, nodes):
                # по дорогам не дойти (другой участок карты) - через переход, потом дальше пешком
                from . import travel
                self.state = "pass"
                self.sub = travel.Travel(self.user, self.world, self.world.map_id, log=self.log, goal=nodes,
                                         goal_name=f"{KIND_RU[self.kind][1]} {self.point}")
                self.sub.start()
                return self._pass_tick()
            return self._visit_failed(f"нет пути {node} -> {self.point}")
        self.walk_tries, self.walk_left = service.walk_progress(self.walk_tries, self.walk_left, path)
        if self.walk_tries > WALK_TRIES:
            return self._visit_failed(f"не дошёл до {self.point}: {WALK_TRIES} ходов без продвижения")
        points = self.world.turn_points[0] if self.world.turn_points else None
        part = graph.reachable(path, node, points)
        if not part:
            now = time.monotonic()
            if now - self.low_logged > 10.0:      # не каждый проход цикла (журнал 24.11 21:01 - 20 строк в секунду)
                self.low_logged = now
                self.log(f"[сумка] ходов мало ({points:.1f}), жду восстановления" if isinstance(points, (int, float))
                         else "[сумка] ходов мало, жду восстановления")
            self.walk_tries -= 1
            return
        self.user.send({"_t": "MovementCommand", "path": part})
        self.world.start_move(part[-1])
        self.log(f"[сумка] иду в {KIND_RU[self.kind][0]} {self.point}: {node} -> {part[-1]}")

    def _pass_tick(self):
        sub = self.sub
        if sub is None:
            self.state = "walk"
            return
        if not sub.done:
            sub.tick()
        if sub.state == "failed":
            self.sub = None
            self.state = "walk"
            return self._visit_failed(f"через переход карты не вышло: {sub.error}")
        if sub.state == "done":
            self.sub = None
            self.state, self.walk_tries, self.walk_left = "walk", 0, None
            return self._walk()

    def _visit_failed(self, why):
        self.log(f"[сумка] {KIND_RU[self.kind][0]}: {why}")
        if self.inside:
            self._leave()
            return
        if self.points and self.state in ("info", "enter", "wait_service"):
            return self._go(self.points.pop(0))   # у точки нет нужного сервиса - следующая
        self._next()

    def _leave(self):
        inst = self.instance
        self.inside, self.instance = False, None
        self.state = "leave"
        if inst:
            self.user.send({"_t": "LeaveServiceCommand", "serviceInstanceId": inst})
        self.deadline = None
        self.pause_until = time.monotonic() + 1.0
        self.log(f"[сумка] вышел из {KIND_RU[self.kind][1]}")
        if inst and self.kind in ("bank", "bank_take") and self.on_bank_visit:
            self.on_bank_visit()

    def _inside(self):
        """Сервис открыт: магазин - GetShopStateCommand, банк - GetBankStateCommand (как ShowShopCMD/ShowBankCMD),
        мастерская - список того, что можно разобрать (CraftView «Разобрать» -> getDisassemblableItems)."""
        self.inside = True
        self.deadline = None
        if self.kind == "shop":
            self.state = "selling"
            self._send({"_t": "GetShopStateCommand", "suitableOnly": False}, "shop_state")
        elif self.kind == "workshop":
            self.state = "craft"
            self._send(b2c(DIS_LIST_METHOD), "dis_list")
        else:
            self.state = "banking" if self.kind == "bank" else "taking"
            self._send({"_t": "GetBankStateCommand"}, "bank_state")

    def _sell_next(self):
        items = self.inv.items()
        it = inv_mod.next_to_sell(items, self.done_ids, self.rules, keep_fragments="frags" in self.opts)
        if it is None:
            return self._next()
        self.done_ids.add(it["id"])
        self.step = it
        self._send({"_t": "SellItemCommand", "itemId": it["id"], "count": it["count"]}, "sell")

    def _bank_next(self):
        it = inv_mod.next_to_deposit(self.inv.items(), self.done_ids, self.rules, keep_fragments="frags" in self.opts,
                                     skip_sale="sell" in self.opts, sale_except=self._sale_except())
        if it is None:
            return self._next()
        self._bank_verify(it)      # 21.12: прошлую отправку в пачку проверить - легло ли
        # 25.11 (пользователь): ресурсы, которые уже есть в банке, ложились в новую ячейку - бот всегда брал пустую.
        # Как клиент: есть пачка с местом - докладываем в неё; не влезло всё - остаток следующим шагом.
        # 21.12 (пользователь): пачка не приняла - вещь уходит в свободную ячейку банка (bank_flat - сразу туда).
        stack = None if it["id"] in self.bank_flat else self.inv.bank_stack(it, self.bank_pending, self.bank_bad)
        if stack is not None:
            cid, order, count = stack
            have = int(self.inv.containers[cid]["slots"][order].get("count") or 1)
            was, added = self.bank_pending.get((cid, order), (have, 0))
            self.bank_pending[(cid, order)] = (have, (added if was == have else 0) + count)
            self.bank_last = {"id": it["id"], "count": int(it["count"]), "stack": (cid, order)}
            self.step = dict(it, count=count)
            self._send({"_t": "MoveItemsCommand", "source": inv_mod.FAMILY_INVENTORY, "target": inv_mod.FAMILY_BANK,
                        "itemId": it["id"], "count": count, "bagId": cid, "bagOrder": order}, "deposit")
            return
        target = self.inv.bank_target(self.bank_used)
        if target is None:
            self.log("[сумка] банк полон")
            return self._next()
        self.bank_used.add(target)
        self.done_ids.add(it["id"])
        self.bank_last = None
        self.step = it
        self._send({"_t": "MoveItemsCommand", "source": inv_mod.FAMILY_INVENTORY, "target": inv_mod.FAMILY_BANK,
                    "itemId": it["id"], "count": it["count"], "bagId": target[0], "bagOrder": target[1]}, "deposit")

    def _bank_verify(self, it):
        """Прошлая отправка была в пачку банка - проверить, что вещь легла. Сервер может ответить без ошибки, а
        переезда нет (журнал 13.12: «в банк Орихалковый слиток x810», а слиток остался в сумке). Тогда эта ячейка
        больше не трогаем - вещь уйдёт в свободную ячейку."""
        last, self.bank_last = self.bank_last, None
        if not last or last["stack"] is None or last["id"] != it["id"]:
            return
        if int(it["count"]) < last["count"]:
            return                 # часть (или всё) ушла - пачка работает
        cid, order = last["stack"]
        self.bank_bad.add((cid, order))
        self.bank_flat.add(it["id"])
        self.bank_pending.pop((cid, order), None)
        self.log(f"[сумка] «{it['name']}» не легло в пачку банка - положу в свободную ячейку")

    # ---- тёмные кристаллы (усиление персонажа) ----
    def _start_crystals(self):
        self.state = "crystals"
        self._crystal_next(first=True)

    def _crystal_next(self, first=False):
        it = inv_mod.next_char_sharpener(self.inv.items(), self.crystal_done)
        if it is None:
            return self._next()
        level, until = self.world.sharp_level, self.world.sharp_until
        if level is None:
            self.log(f"[сумка] тёмные кристаллы есть («{it['name']}» x{it['count']}), но уровень усиления "
                     f"неизвестен - пропускаю")
            return self._next()
        left_ms = (until or 0) - time.time() * 1000.0
        if level >= SHARP_MAX_LEVEL and left_ms >= SHARP_FULL_MS:
            if first:
                self.log(f"[сумка] усиление {level} (максимум), осталось {left_ms / 3600000:.0f} ч - кристаллы "
                         f"пока не нужны")
            return self._next()
        self.crystal_done.add(it["id"])
        self.step = it
        self.state = "sharpen"
        self._send({"_t": "B2CInvokeMethodCommand", "type": service.SYNC, "methodId": dict(SHARPEN_METHOD),
                    "arguments": [prim(12, int(level)), prim(16, int(it["proto"])), prim(12, int(it["count"]))]},
                   "sharpen")
        self.log(f"[сумка] усиление: «{it['name']}» x{it['count']} (уровень сейчас {level})")

    # ---- разбор «Фрагментов» в мастерской ----
    def _frags(self, items):
        return [it for it in items if inv_mod.is_fragment(it, self.rules)]

    def _start_frag_check(self):
        self.state = "frag_check"
        self._send(b2c(CRAFT_POINTS_METHOD), "craft_points")

    def _frag_plan(self, points):
        need = FRAG_PER_VISIT * self.frag_cost
        if points is None:
            self.log("[сумка] мастерская: ремесленные очки неизвестны - разбор пропускаю")
            return self._next()
        if points < need:
            self.log(f"[сумка] мастерская: ремесленных очков {points}/{need} - разбор «Фрагментов» позже")
            return self._next()
        have = sum(it["count"] for it in self._frags(self.inv.items()))
        if have >= FRAG_PER_VISIT:
            self.plan[:0] = ["workshop"]
        elif self.inv.bank_known and not self._frags(self.inv.bank_items()):
            if have:
                self.plan[:0] = ["workshop"]
            else:
                self.log("[сумка] мастерская: «Фрагментов» нет ни в сумке, ни в банке")
        else:
            self.take_need = FRAG_PER_VISIT - have
            self.plan[:0] = ["frag_bank", "workshop"]
        self._next()

    def _start_frag_bank(self):
        self._visit("bank_take")

    def _take_next(self):
        if self.take_need <= 0:
            return self._next()
        it = next((i for i in self._frags(self.inv.bank_items()) if i["id"] not in self.done_ids), None)
        if it is None:
            if self.take_need >= FRAG_PER_VISIT:
                self.log("[сумка] в банке «Фрагментов» нет")
                self.plan = [s for s in self.plan if s != "workshop"]
            return self._next()
        target = self.inv.bag_target(self.bank_used)
        if target is None:
            self.log("[сумка] сумка полна - «Фрагменты» из банка не взять")
            return self._next()
        count = min(it["count"], self.take_need)
        self.bank_used.add(target)
        self.done_ids.add(it["id"])
        self.step = dict(it, count=count)
        self._send({"_t": "MoveItemsCommand", "source": inv_mod.FAMILY_BANK, "target": inv_mod.FAMILY_INVENTORY,
                    "itemId": it["id"], "count": count, "bagId": target[0], "bagOrder": target[1]}, "take")

    def _start_workshop(self):
        if not self._frags(self.inv.items()):
            self.log("[сумка] мастерская: «Фрагментов» в сумке нет")
            return self._next()
        known = load_workshops()
        key = str(self.world.map_id)
        if key in known:
            if not known[key]:
                self.log(f"[сумка] на карте {self.world.map_id} мастерской нет (уже искал) - разбор пропускаю")
                return self._next()
            return self._visit("workshop", known[key])
        self.scan = scan_candidates(self.world.graph, self.world.map_id)[:SCAN_MAX]
        self.scan_found = []
        self.kind = "workshop"
        self.log(f"[сумка] ищу мастерскую на карте {self.world.map_id}: спрашиваю {len(self.scan)} точек")
        self._scan_next()

    def _scan_next(self):
        self.state = "scan"
        if not self.scan:
            save_workshops(self.world.map_id, self.scan_found)
            if not self.scan_found:
                self.log(f"[сумка] на карте {self.world.map_id} мастерской не нашёл")
                return self._next()
            self.log(f"[сумка] мастерская на карте {self.world.map_id}: {', '.join(self.scan_found)}")
            return self._visit("workshop", self.scan_found)
        self.scan_point = self.scan.pop(0)
        self._send(service.get_service_info(self.world.map_id, self.scan_point), "scan")

    def _dis_next(self):
        if self.dis_done >= FRAG_PER_VISIT:
            return self._next()
        if self.craft_points is not None and self.craft_points < self.frag_cost:
            self.log(f"[сумка] ремесленных очков {self.craft_points} - на разбор не хватает")
            return self._next()
        allowed = {iid: cost for iid, cost in self.dis_queue}
        it = next((i for i in self._frags(self.inv.items()) if i["id"] in allowed), None)
        if it is None:
            if not self.dis_done:
                self.log("[сумка] мастерская не предлагает разобрать ни один «Фрагмент» из сумки")
            return self._next()
        self.frag_cost = allowed[it["id"]] or self.frag_cost
        self.step = it
        self.state = "dis"
        self._send(b2c(DISASSEMBLE_METHOD, [prim(6, int(it["id"]))]), "dis")

    # ---- VIP-сундуки ----
    def _start_vip(self):
        self.vip_round += 1
        self.done_ids = set()
        self._vip_next(first=True)

    def _vip_next(self, first=False):
        items = self.inv.items()
        it = inv_mod.next_vip_chest(items, self.done_ids, self.inv.free())
        if it is None:
            if first:
                has = any(inv_mod.CHEST_RE.search(i["name"]) and inv_mod.VIP_RE.search(i["name"]) for i in items)
                if has:
                    self.log(f"[сумка] VIP-сундуки есть, но в сумке меньше {inv_mod.CHEST_MIN_FREE} свободно")
                return self._next()
            # что-то открыли - выпавшее разобрать (из сундуков падают тёмные кристаллы - их тратим) и снова в банк,
            # потом ещё круг сундуков
            crystals = ["crystals"] if "crystals" in self.opts else []
            if "bank" in self.opts and self.vip_round < VIP_ROUNDS:
                self.plan[:0] = ["resolve"] + crystals + ["bank", "vip"]
            elif self.vip_round < VIP_ROUNDS:
                self.plan[:0] = ["resolve"] + crystals + ["vip"]
            else:
                self.plan[:0] = ["resolve"] + crystals
            return self._next()
        self.done_ids.add(it["id"])
        self.step = it
        self.state = "vip_open"
        self._send({"_t": "UseLotteryTicketCommand", "itemId": it["id"]}, "vip")

    # ---- входящие ----
    def feed(self, msg):
        if not isinstance(msg, dict) or self.state in ("idle", "done"):
            return False
        t = msg.get("_t")
        what = self.waiting.pop(msg.get("replyOn"), None) if msg.get("replyOn") is not None else None
        if self.state == "pass" and self.sub is not None:     # идём через переход карты - его сообщения
            if self.sub.feed(msg):
                return True
        if t == "ActiveServiceChangedNotify" and self.state in ("enter", "wait_service"):
            info = msg.get("serviceInfo") or {}
            # Что открылось - по типу сервиса, как клиент (ServiceManager.showService: serviceInstanceId.serviceId
            # .type -> ShowShopCMD / ShowBankCMD / ShowCraftCMD). hostInfo сервер шлёт и для магазина с банком
            # (журнал 24.11 20:26 и 21:01: из-за проверки hostInfo бот входил и сразу выходил - постфарм не работал).
            self.instance = info.get("serviceInstanceId")
            got = ((self.instance or {}).get("serviceId") or {}).get("type") if isinstance(self.instance, dict) \
                else None
            want = KIND_SERVICE[self.kind]
            if got is not None and service.enum_id(got) != service.enum_id(want):
                self.log(f"[сумка] открылся не тот сервис ({got}, ждал {want}) - выхожу")
                self.inside = True
                self._visit_failed("не тот сервис")
                return True
            self._inside()
            return True
        if what is None:
            return False
        err = t in ("CommandErrorReply", "CommandFailedReply") or (t == "B2CInvocationResult" and bool(msg.get("error")))
        if what == "sharpen":
            it = self.step
            if err:
                why = msg.get("errorCode") or msg.get("code") or msg.get("result") or t
                self.log(f"[сумка] усиление «{it['name']}» не прошло: {why}")
            else:
                self.crystals_used += it["count"]
                self.log(f"[сумка] усилил персонажа: «{it['name']}» x{it['count']}"
                         + (f" (ответ {msg.get('result')})" if msg.get("result") is not None else ""))
                if self.on_crystals:
                    self.on_crystals(it["count"])
            self.deadline = None
            self.pause_until = time.monotonic() + SHARPEN_PAUSE   # StatsChangeNotify с новым уровнем
            self.state = "crystals"
            return True
        if what == "resolve":
            if not err:
                self.inv.feed(msg)
            self._next()
            return True
        if what == "repair_price":
            price = None if err else msg.get("price")
            gold = self.gold() if callable(self.gold) else None
            if not price or price <= 0:
                self._next()
            elif gold is not None and gold < price:
                self.log(f"[сумка] на починку не хватает: нужно {inv_mod.fmt_money(price)}")
                self._next()
            else:
                self._send({"_t": "RepairAllCommand"}, "repair")
                self.log(f"[сумка] чиню снаряжение за {inv_mod.fmt_money(price)}")
            return True
        if what == "repair":
            if err:
                self.log(f"[сумка] починка не прошла: {msg.get('errorCode') or t}")
            self._next()
            return True
        if what == "craft_points":
            self.craft_points = None if err else _num(msg.get("result"))
            self._frag_plan(self.craft_points)
            return True
        if what == "scan":
            if not err and any(isinstance(b, dict) and b.get("serviceType") == WORKSHOP
                               for b in msg.get("services") or []):
                self.scan_found.append(self.scan_point)
            self.deadline = None
            self.pause_until = time.monotonic() + SCAN_PAUSE
            self.state = "scan_wait"
            return True
        if what == "dis_list":
            self.deadline = None
            res = msg.get("result") if not err else None
            rows = (res or {}).get("items") if isinstance(res, dict) else None
            self.dis_queue = [(int(r["itemId"]), _num(r.get("disassembleCost")))
                              for r in rows or [] if isinstance(r, dict) and r.get("itemId") is not None
                              and int(r.get("minimalSkill") or 0) <= int(r.get("professionSkill") or 0)]
            self.dis_done = 0
            self._dis_next()
            return True
        if what == "dis":
            it = self.step
            res = msg.get("result") if not err else None
            if err or not isinstance(res, dict):
                self.log(f"[сумка] «{it['name']}» не разобрался: {msg.get('errorCode') or msg.get('result') or t}")
                self.dis_queue = [q for q in self.dis_queue if q[0] != it["id"]]
            else:
                self.dis_done += 1
                self.disassembled += 1
                if res.get("craftPoints") is not None:
                    self.craft_points = _num(res["craftPoints"])
                got = []
                for part in ("gainedItems", "mailedItems"):
                    for q in ((res.get(part) or {}).get("value") or []):
                        if isinstance(q, dict) and q.get("prototypeId") is not None:
                            name = str((self.inv.protos.get(int(q["prototypeId"])) or {}).get("name") or "").strip()
                            got.append(f"{name or q['prototypeId']} x{q.get('quantity') or 1}"
                                       + (" (почтой)" if part == "mailedItems" else ""))
                self.log(f"[сумка] разобрал «{it['name']}»: " + (", ".join(got) if got else "ничего не выпало")
                         + (f"; очков осталось {self.craft_points}" if self.craft_points is not None else ""))
            self.deadline = None
            self.pause_until = time.monotonic() + DIS_PAUSE
            self.state = "craft"
            return True
        if what == "take":
            it = self.step
            if err:
                self.log(f"[сумка] не взял из банка «{it['name']}»: {msg.get('errorCode') or t}")
            else:
                self.take_need -= it["count"]
                self.log(f"[сумка] взял из банка «{it['name']}»" + (f" x{it['count']}" if it["count"] > 1 else ""))
            self.deadline = None
            self.pause_until = time.monotonic() + BANK_PAUSE
            self.state = "taking"
            return True
        if what == "bank_resolve":
            if not err:
                self.inv.feed(msg)
            self.deadline = None
            self.state = "taking"
            return True
        if what == "info":
            want = KIND_SERVICE[self.kind]
            banner = next((b for b in msg.get("services") or [] if isinstance(b, dict)
                           and b.get("serviceType") == want), None)
            if err or banner is None:
                self._visit_failed(f"на точке {self.point} нет {KIND_RU[self.kind][1]}")
                return True
            self.banner = banner
            self.state = "enter"
            self._send(service.enter_service(banner["serviceId"]), "enter")
            self.log(f"[сумка] вхожу: {banner.get('name') or self.point}")
            return True
        if what == "enter":
            rid = None if err else service.enum_id(msg.get("result"))
            if rid not in service.ENTER_OK:
                self._visit_failed(f"не пускает ({msg.get('result') or t})")
            elif self.state == "enter":
                self.state = "wait_service"
                self.deadline = time.monotonic() + STEP_TIMEOUT
            return True
        if what == "shop_state":
            self.deadline = None
            self._sell_next()
            return True
        if what == "bank_state":
            self.deadline = None
            if err:
                self._visit_failed("банк не ответил состоянием")
                return True
            self.inv.feed(msg)
            if self.kind == "bank_take":
                missing = self.inv.missing_protos(bank=True)
                if missing:     # названия вещей банка - чтобы узнать «Фрагменты»
                    self.state = "bank_resolve"
                    self._send({"_t": "ResolveItemPrototypeCommand", "prototypes": missing}, "bank_resolve")
                else:
                    self._take_next()
                return True
            free = self.inv.bank_free()
            self.log(f"[сумка] в банке свободно {free if free is not None else '?'}")
            self._bank_next()
            return True
        if what == "sell":
            it = self.step
            if err:
                self.refused.add(it["id"])
                self.log(f"[сумка] не продалось «{it['name']}»: {msg.get('errorCode') or t}")
            else:
                self.sold += 1
                self.sold_money += it["price"] * it["count"]
                self.log(f"[сумка] продал «{it['name']}»" + (f" x{it['count']}" if it["count"] > 1 else "")
                         + f" ~{inv_mod.fmt_money(it['price'] * it['count'])}")
                if self.on_sold:
                    self.on_sold(1, it["price"] * it["count"])
            self.deadline = None
            self.pause_until = time.monotonic() + SELL_PAUSE
            self.state = "selling"
            return True
        if what == "deposit":
            it = self.step
            if err:
                last, self.bank_last = self.bank_last, None
                stack = last["stack"] if last and last.get("id") == it["id"] else None
                why = msg.get("errorCode") or t
                if stack is not None:
                    # 21.12 (пользователь): в пачку не легло - не отступаем, эта же вещь уйдёт в свободную ячейку
                    self.bank_bad.add(stack)
                    self.bank_flat.add(it["id"])
                    self.bank_pending.pop(stack, None)
                    self.log(f"[сумка] «{it['name']}» не легло в пачку банка ({why}) - положу в свободную ячейку")
                else:
                    self.bank_pending = {}     # не легло - ничего не доложили
                    self.done_ids.add(it["id"])    # докладывали в пачку - повторно не пробуем
                    self.log(f"[сумка] не легло в банк «{it['name']}»: {why}")
            else:
                self.deposited += 1
                self.log(f"[сумка] в банк «{it['name']}»" + (f" x{it['count']}" if it["count"] > 1 else ""))
                if self.on_bank:
                    self.on_bank(1)
            self.deadline = None
            self.pause_until = time.monotonic() + BANK_PAUSE
            self.state = "banking"
            return True
        if what == "destroy":
            it = self.step
            if err:
                self.log(f"[сумка] не удалилось «{it['name']}»: {msg.get('errorCode') or t}")
            else:
                self.destroyed += 1
                self.log(f"[сумка] удалил «{it['name']}» (продать нельзя)")
                if self.on_destroy:
                    self.on_destroy(1)
            self.deadline = None
            self.pause_until = time.monotonic() + SELL_PAUSE
            self.state = "destroying"
            return True
        if what == "vip":
            it = self.step
            if err:
                code = str(msg.get("errorCode") or t)
                self.log(f"[сумка] VIP-сундук «{it['name']}» не открылся: {code}")
                if "NOT_ENOUGH_FREE_SLOTS" in code:
                    self.state = "vip_wait"
                    self.done_ids = set(self.done_ids) | {i["id"] for i in self.inv.items()}   # хватит
            else:
                got = [str(r.get("prototypeId") or r) for r in msg.get("result") or [] if r]
                self.vip_opened += 1
                self.log(f"[сумка] открыл «{it['name']}»" + (f": выпало {len(got)}" if got else ""))
                if self.on_vip:
                    self.on_vip(1)
            self.deadline = None
            self.pause_until = time.monotonic() + VIP_PAUSE
            self.state = "vip"
            return True
        return False

    def tick(self):
        if self.state in ("idle", "done"):
            return
        now = time.monotonic()
        if self.visit_end and self.inside and now > self.visit_end:
            self.visit_end = None
            self.log("[сумка] визит дольше 5 мин - выхожу")
            self.plan = [s for s in self.plan if s not in ("shop", "bank")]
            return self._leave()
        if self.state == "walk":
            return self._walk()
        if self.state == "pass":
            return self._pass_tick()
        if now < self.pause_until:
            return
        if self.state == "leave":
            return self._next()
        if self.state == "selling" and not self.waiting:
            return self._sell_next()
        if self.state == "banking" and not self.waiting:
            return self._bank_next()
        if self.state == "destroying" and not self.waiting:
            return self._destroy_next()
        if self.state in ("vip", "vip_wait") and not self.waiting:
            return self._vip_next()
        if self.state == "crystals" and not self.waiting:
            return self._crystal_next()
        if self.state == "taking" and not self.waiting:
            return self._take_next()
        if self.state == "craft" and not self.waiting:
            return self._dis_next()
        if self.state == "scan_wait":
            return self._scan_next()
        if self.deadline and now > self.deadline:
            what = next(iter(self.waiting.values()), self.state)
            self.waiting = {}
            self.deadline = None
            if self.state == "scan":
                return self._scan_next()     # точка не ответила - следующая
            self.log(f"[сумка] нет ответа на шаге {what} за {STEP_TIMEOUT:.0f} с")
            if self.kind and self.state in ("info", "enter", "wait_service", "selling", "banking", "taking",
                                            "bank_resolve", "craft", "dis"):
                return self._visit_failed("нет ответа")
            self._next()

