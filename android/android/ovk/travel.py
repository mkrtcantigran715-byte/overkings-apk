"""Переход на другую карту через порталы - тем же порядком, что у клиента.

Клиент (navigation/ServiceManager.enterServiceRequest -> map2/controller/EnterPortaCMD.as):
 1. Дойти до узла точки портала `_srv_N` (граф карты).
 2. GetServiceInfo{servicePoint} -> GetServiceInfoReply: баннер с serviceType PORTAL (105),
    specificDescription = AdvMapPortalInfo{destinationMapId, portalType}.
 3. GetPortalInfoCommand{nodeId = текущий узел, portalServiceId = баннер.serviceId} -> GetPortalInfoReply{minLevel,
    maxLevel, dangerous, pillage}. Уровень вне диапазона - клиент не пускает (и мы тоже).
 4. EnterServiceCommand{targetServiceId} -> EnterServiceReply; сервер переносит персонажа: EnterRegionNotify с новой
    картой. Клиент грузит карту и шлёт MapLoadedCommand (GetAMContentCMD.loadResourceComplete) - шлём и мы.
Цепочка порталов между картами - data/world_links.py (targets.route).

Переход внутри карты (ovk/passages.py): точка-портал той же карты с узлами на двух участках дорог. Нужен, когда
до цели (портала на другую карту, данжа - goal) пешком по дорогам не дойти; вход тем же порядком, прибыли - узел
персонажа на участке за переходом. Travel(goal=узлы) - только дойти до участка, откуда цель достижима пешком.

Камнем телепорта (cmd/character/TeleportCharacterCMD.as, «куда угодно»): одна команда на основной узел
TeleportCharacterCommand{itemId = камень в сумке, locationId = карта, serviceId = точка телепорта карты (каталог:
teleports), useRunicStone = рунический камень} -> CommandExecutedReply; дальше EnterRegionNotify/SetCurrentNodeNotify
на новом месте. Не вышло (нет камня, отказ, нет прибытия) - на другую карту идём пешком порталами.
"""
import time

from . import passages, service, targets

PORTAL = "ServiceType#105"
STEP_TIMEOUT = 30.0
ARRIVE_TIMEOUT = 45.0


class Travel:
    """Пошагово: feed(msg) - сообщения основного узла, tick() - раз в цикл. state: walk / info / portal / enter /
    arrive / done / failed."""

    def __init__(self, user, world, dest_map, log=print, stone=None, point=None, goal=None, goal_name=None):
        self.user, self.world, self.dest, self.log = user, world, int(dest_map), log
        self.stone = stone       # (itemId, рунический?, имя) - переход камнем; None - пешком
        self.point = point       # точка телепорта на карте назначения
        self.goal = [int(n) for n in goal] if goal else None   # узлы цели на этой карте (данж, магазин)
        self.goal_name = goal_name
        self.goal_point = None   # точка цели (_srv_N) - для карты в окне
        self.via = None          # (точка перехода, узлы на моём участке, узлы за переходом, карта) - идём через него
        self.map_loads = None
        self.passed = 0          # сколько переходов внутри карты пройдено
        self.from_map = None
        self.used_stone = False
        self.state = "idle"
        self.error = None
        self.hops = None
        self.hop = None          # (с карты, на карту, точка)
        self.banner = None
        self.waiting = {}
        self.deadline = None
        self.walk_tries = 0
        self.walk_left = None    # сколько узлов оставалось до цели; лимит ходов - только на ходы без продвижения
        self._low_at = 0.0       # время прошлой записи «ходов мало» - не чаще раза в 10 с (иначе спам каждый цикл)

    # ---- шаги ----
    def start(self):
        self.from_map = self.world.map_id
        if self.stone and self.point:
            return self._teleport()
        self._start_walk()

    def _teleport(self):
        item_id, runic, name = self.stone
        self.state = "teleport"
        seq = self.user.send({"_t": "TeleportCharacterCommand", "itemId": int(item_id), "locationId": self.dest,
                              "serviceId": self.point, "useRunicStone": bool(runic)})
        self.waiting[seq] = "teleport"
        self.deadline = time.monotonic() + STEP_TIMEOUT
        self.log(f"[путь] камень телепорта «{name}»: на карту {self.dest}, точка {self.point}")

    def _point_nodes(self):
        graph = self.world.graph
        svc = graph.services.get(self.point) if graph and self.point else None
        return svc["nodes"] if svc else []

    def _stone_failed(self, why):
        self.log(f"[путь] камнем не вышло: {why}")
        self.stone = None
        if self.world.map_id == self.dest:
            if self.from_map == self.dest:     # прыжок по той же карте - просто идём пешком к данжу
                self._fail(why)
            else:
                self.state = "done"
            return
        self.log("[путь] иду пешком порталами")
        self._start_walk()

    def _start_walk(self):
        if self.goal is not None and self.world.map_id == self.dest:
            self.hops, self.hop = [], None
            self.state, self.walk_tries, self.walk_left, self.deadline = "walk", 0, None, None
            return self._walk()
        self.hops = targets.route(self.world.map_id, self.dest)
        if self.hops is None:
            return self._fail(f"нет пути порталами с карты {self.world.map_id} на {self.dest}")
        if not self.hops:
            self.state = "done"
            return
        self.log(f"[путь] на карту {self.dest}: " + " -> ".join(f"{a}->{b} ({p})" for a, b, p in self.hops))
        self._next_hop()

    def _next_hop(self):
        if self.world.map_id == self.dest:
            self.state = "done"
            self.log(f"[путь] на карте {self.dest}")
            return
        self.hop = next((h for h in self.hops if h[0] == self.world.map_id), None)
        if self.hop is None:   # занесло не туда - строим заново
            self.hops = targets.route(self.world.map_id, self.dest)
            if not self.hops:
                return self._fail(f"нет пути порталами с карты {self.world.map_id} на {self.dest}")
            self.hop = self.hops[0]
        self.state, self.walk_tries, self.walk_left, self.deadline = "walk", 0, None, None
        self._walk()

    def _walk(self):
        graph, node = self.world.graph, self.world.map_node
        if graph is None:
            return self._fail(f"нет графа карты {self.world.map_id}")
        if self.via is not None:
            nodes, what = self.via[1], f"переходу {self.via[0]}"
        elif self.hop is None:          # goal: дойти до участка, откуда цель видна пешком
            if node in self.goal or graph.path_to_any(node, self.goal) is not None:
                self.state = "done"
                if self.passed:
                    self.log(f"[путь] за переходом: дальше до «{self.goal_name or 'цели'}» пешком")
                return
            if not self._pick_passage(self.goal, f"«{self.goal_name}»" if self.goal_name else "цели"):
                return
            nodes, what = self.via[1], f"переходу {self.via[0]}"
        else:
            svc = graph.services.get(self.hop[2])
            nodes = svc["nodes"] if svc else []
            if not nodes:
                return self._fail(f"на карте {self.world.map_id} нет точки портала {self.hop[2]}")
            what = f"порталу {self.hop[2]} (на карту {self.hop[1]})"
            if node not in nodes and graph.path_to_any(node, nodes) is None:
                if not self._pick_passage(nodes, f"портала {self.hop[2]}"):
                    return
                nodes, what = self.via[1], f"переходу {self.via[0]}"
        if node in nodes:
            return self._ask_info()
        if self.world.moving:
            return
        path = graph.path_to_any(node, nodes)
        if path is None:
            where = f"переход {self.via[0]}" if self.via is not None else f"портал {self.hop[2]}"
            return self._fail(f"нет пути {node} -> {where}")
        self.walk_tries, self.walk_left = service.walk_progress(self.walk_tries, self.walk_left, path)
        if self.walk_tries > 15:
            return self._fail(f"не дошёл к {what}: 15 ходов без продвижения")
        points = self.world.turn_points[0] if self.world.turn_points else None
        part = graph.reachable(path, node, points)
        if not part:
            now = time.monotonic()      # 25.11: walk_tries держался на 1 - условие логировало каждый цикл (спам
            if now - self._low_at > 10.0:   # ~10 строк/с). Теперь не чаще раза в 10 с, как в постфарме и service
                self._low_at = now
                self.log(f"[путь] ходов мало ({points}), жду восстановления")
            self.walk_tries -= 1
            return
        self.user.send({"_t": "MovementCommand", "path": part})
        self.world.start_move(part[-1])
        self.log(f"[путь] иду к {what}: {node} -> {part[-1]}, "
                 f"{len(part)} узлов, ходов {graph.moves(part, node):.1f}")

    def _pick_passage(self, nodes, name):
        """Пешком до nodes не дойти - первый переход внутри карты на пути к ним. False - пути нет (уже _fail)."""
        got = passages.first_pass(self.world.graph, self.world.map_id, self.world.map_node, nodes)
        if got is None or not got[1]:
            self._fail(f"нет пути {self.world.map_node} -> {name} (и через переходы карты тоже)")
            return False
        self.via = (got[0], got[1], got[2], self.world.map_id)
        self.walk_tries, self.walk_left = 0, None
        self.log(f"[путь] до {name} по дорогам не дойти - иду через переход карты {got[0]}")
        return True

    def _ask_info(self):
        self.state = "info"
        point = self.via[0] if self.via is not None else self.hop[2]
        seq = self.user.send(service.get_service_info(self.world.map_id, point))
        self.waiting[seq] = "info"
        self.deadline = time.monotonic() + STEP_TIMEOUT

    def _fail(self, why):
        if self.via is not None:          # переход не сработал - в этом запуске путь через него не строим
            passages.mark_broken(self.via[3], self.via[0])
            why += f" (переход {self.via[0]} больше не пробую)"
        self.state, self.error, self.deadline = "failed", why, None
        self.log("[путь] не вышло: " + why)

    # ---- входящие ----
    def feed(self, msg):
        """True - сообщение наше (дальше не разбирать)."""
        if not isinstance(msg, dict) or self.state in ("idle", "done", "failed"):
            return False
        t = msg.get("_t")
        what = self.waiting.pop(msg.get("replyOn"), None) if msg.get("replyOn") is not None else None
        if t in ("CommandErrorReply", "CommandFailedReply") and what == "teleport":
            self._stone_failed(f"сервер отказал: {msg.get('errorCode') or msg.get('reason') or t}")
            return True
        if t in ("CommandErrorReply", "CommandFailedReply") and what:
            self._fail(f"отказ на шаге {what}: {msg}")
            return True
        if what == "teleport" and t == "CommandExecutedReply":
            self.used_stone = True
            self.state = "arrive_tp"
            self.deadline = time.monotonic() + ARRIVE_TIMEOUT
            return True
        if what == "info" and t == "GetServiceInfoReply":
            portals = [b for b in msg.get("services") or [] if isinstance(b, dict) and b.get("serviceType") == PORTAL]
            if self.via is not None:     # переход той же карты: назначение - эта карта или не указано
                want = [b for b in portals if (b.get("specificDescription") or {}).get("destinationMapId")
                        in (None, self.world.map_id)]
            else:
                want = [b for b in portals
                        if ((b.get("specificDescription") or {}).get("destinationMapId")) == self.hop[1]]
            self.banner = (want or portals or [None])[0]
            if self.banner is None:
                self._fail(f"на точке {self._point_label()} нет портала")
                return True
            self.state = "portal"
            seq = self.user.send({"_t": "GetPortalInfoCommand", "nodeId": int(self.world.map_node),
                                  "portalServiceId": self.banner["serviceId"]})
            self.waiting[seq] = "portal"
            self.deadline = time.monotonic() + STEP_TIMEOUT
            return True
        if what == "portal" and t == "GetPortalInfoReply":
            level = getattr(self.world, "level", None)   # ставит probe_login из LoginReply
            lo, hi = msg.get("minLevel"), msg.get("maxLevel")
            if level is not None and lo is not None and hi is not None and not lo <= level <= hi:
                self._fail(f"{self._point_label()} - уровни {lo}-{hi}, у персонажа {level}")
                return True
            self.state = "enter"
            seq = self.user.send(service.enter_service(self.banner["serviceId"]))
            self.waiting[seq] = "enter"
            self.deadline = time.monotonic() + STEP_TIMEOUT
            self.map_loads = getattr(self.world, "map_loads", None)
            kind = (self.banner.get("specificDescription") or {}).get("portalType")
            if self.via is not None:
                sid = self.banner.get("serviceId")
                sid = sid.get("id") if isinstance(sid, dict) else sid
                self.log(f"[путь] вхожу в переход карты {self.via[0]} ({kind}, сервис {sid}"
                         + (", опасная" if msg.get("dangerous") else "") + ")")
            else:
                self.log(f"[путь] вхожу в портал {self.hop[2]} на карту {self.hop[1]} ({kind}"
                         + (", опасная" if msg.get("dangerous") else "") + ")")
            return True
        if what == "enter" and t == "EnterServiceReply":
            rid = service.enum_id(msg.get("result"))
            if rid not in service.ENTER_OK:
                self._fail(f"портал не пускает: {service.ENTER_REASON.get(rid, '?')} ({msg.get('result')})")
            else:
                self.state = "arrive"
                self.deadline = time.monotonic() + ARRIVE_TIMEOUT
            return True
        return False

    def tick(self):
        if self.state == "arrive_tp":
            moved_map = self.world.map_id == self.dest and self.from_map != self.dest
            if moved_map or (self.world.map_id == self.dest and self.world.map_node in self._point_nodes()):
                if moved_map:
                    self.user.send({"_t": "MapLoadedCommand"})   # как клиент после загрузки новой карты
                self.state = "done"
                self.log(f"[путь] камнем перенесло: карта {self.world.map_id}, узел {self.world.map_node}")
                return
            if self.deadline and time.monotonic() > self.deadline:
                self.deadline = None
                return self._stone_failed(f"после команды не перенесло за {ARRIVE_TIMEOUT:.0f} с")
            return
        if self.state == "teleport" and self.deadline and time.monotonic() > self.deadline:
            self.deadline = None
            return self._stone_failed(f"нет ответа за {STEP_TIMEOUT:.0f} с")
        if self.state == "walk":
            self._walk()
        elif self.state in ("enter", "arrive") and self.via is not None:
            if self._passed_via():
                return
        elif self.state in ("enter", "arrive") and self.world.map_id == self.hop[1]:
            self.user.send({"_t": "MapLoadedCommand"})   # как клиент после загрузки новой карты
            self.log(f"[путь] перешёл на карту {self.world.map_id}, узел {self.world.map_node}")
            self._next_hop()
            return
        if self.deadline and time.monotonic() > self.deadline:
            self._fail(f"нет ответа на шаге {self.state} за {STEP_TIMEOUT:.0f} с")

    def _point_label(self):
        if self.via is not None:
            return f"переход карты {self.via[0]}"
        return f"портал {self.hop[2]} на карту {self.hop[1]}"

    def _passed_via(self):
        """Прошли переход внутри карты? Да - дальше пешком (или следующий переход). Ждём - False."""
        sid, _near, far, map_id = self.via
        node = self.world.map_node
        if self.world.map_id != map_id:          # занесло на другую карту - не то, что ждали
            self._fail(f"переход {sid} перенёс на карту {self.world.map_id}, ждали участок карты {map_id}")
            return True
        comp = passages.components(self.world.graph) if self.world.graph is not None else {}
        there = {comp.get(n) for n in far}
        if node is None or (node not in far and comp.get(node) not in there):
            return False
        loads = getattr(self.world, "map_loads", None)
        if loads is not None and self.map_loads is not None and loads != self.map_loads:
            self.user.send({"_t": "MapLoadedCommand"})   # сервер прислал карту заново - как клиент после загрузки
        self.log(f"[путь] прошёл переход {sid}: узел {node}")
        self.via, self.passed = None, self.passed + 1
        self.state, self.walk_tries, self.walk_left, self.deadline = "walk", 0, None, None
        self._walk()
        return True

    @property
    def done(self):
        return self.state in ("done", "failed")
