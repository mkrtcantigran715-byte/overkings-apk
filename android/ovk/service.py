"""Вход в сервис карты (данж) без клиента - тем же порядком, что у клиента.

Порядок (map2/controller/AMServiceClickCMD.as, ResolveServiceInfoCMD.as, navigation/ServiceManager.as,
ShowRemoteServiceCMD.as, commands/navigator/ShowBFCommand.as, battlefield/cmd/BFJoinCMD.as):

 1. Дойти до одного из узлов точки `_srv_N` (граф карты, ovk/advmap.py).
 2. Основной узел: GetServiceInfo{activeQuests, servicePoint: ServiceBindingPoint{locationId, servicePoint}}
    -> GetServiceInfoReply{enabled, services: [ServiceBanner{serviceId, serviceType, name, ...}]}.
 3. Основной узел: EnterServiceCommand{targetServiceId: ServiceBanner.serviceId} -> EnterServiceReply{result,
    captchaLevel}. Успех - SUCCESS(0)/DELAYED_SUCCESS(4)/OTHER_SERVICE_IS_ACTIVE/UNKNOWN_INSTANCE (клиент ждёт дальше).
 4. Основной узел присылает ActiveServiceChangedNotify{serviceInfo: ServiceInfo{hostInfo, captchaLevel,
    serviceInstanceId}} - адрес сервисного узла.
 5. Второе TCP-соединение на hostInfo. Первым пакетом - B2C-вызов
    ServiceNodeAuthForClientFacade.authSession(serviceNodeAuthToken, clusterId, charId, locale):
    B2CInvokeMethodCommand{methodId: GlobalMethodId{-1954216855, -11344586}, type: SYNC,
    arguments: [строка токена, ClusterId, long charId, строка locale]}. Токен - EnterWorldReply.authToken,
    clusterId - LoginReply.loginInfo.clusterId. Ответ: B2CInvocationResult{result: AuthSessionResult{success}}.
 6. Сервисный узел: BattlefieldJoinCommand -> BattlefieldJoinReply (поле боя: я, игроки, препятствия, трупы).
 7. Основной узел: CaptchaCommand, если captchaLevel > 0 (клиент показывает окно капчи после входа - ShowCaptchaCMD,
    отправка CaptchaCMD идёт на основной узел). Сервисный узел: BattlefieldJoinCompleteCommand.

Если при входе в мир персонаж уже в сервисе (EnterWorldReply.activeServiceInfo), шаги 1-4 пропускаются.
Бой и выход через камень выхода - ovk/battle.py; камень выхода выставляет leaving, и закрытие сервисного узла
после него - не обрыв, а выход (состояние "left").
"""
import time

from . import captcha, cooldowns, prophecy

BATTLEFIELD = "ServiceType#101"
AUTH_METHOD = {"_t": "GlobalMethodId", "interfaceId": -1954216855, "methodId": -11344586}
SYNC = "InvocationType#0"
# EnterServiceResult, при которых клиент ждёт ActiveServiceChangedNotify (ServiceManager.onEnterReply):
# SUCCESS 0, OTHER_SERVICE_IS_ACTIVE 1, UNKNOWN_INSTANCE 3, DELAYED_SUCCESS 4. Остальное - отказ (2 закрыт, 5 нельзя,
# 6 полон, 7 замок, 8 сложность, 9 мало силы, 10 осада).
ENTER_OK = {0, 1, 3, 4}
ENTER_REASON = {2: "данж закрыт (SERVICE_LOCKED: групповой/не активирован)", 5: "нельзя (NOT_ALLOWED)",
                6: "экземпляр полон", 7: "закрыт замком", 8: "сложность недоступна", 9: "мало силы персонажа",
                10: "осада"}
STEP_TIMEOUT = 30.0        # с на каждый шаг после похода
# Подключений к сервисному узлу и пауза между ними. Узел молча рвёт связь ~7 с после авторизации, пока не
# "готов": 23.11 19:47 вход прошёл с 3-й попытки (через 24 с), 20:07 (персонаж уже в данже) - 3 попытки за 24 с
# не хватило. Повторы дешёвые (это не вход в аккаунт, аренду не трогают) - даём до ~1 мин.
SERVICE_TRIES = 6
SERVICE_RETRY_DELAY = 8.0


REJOIN_MAX = 2    # бой брошен, персонаж остался в данже - столько раз заходим в него снова, потом выходим


def active_target(info, map_id, find=None):
    """Цель маршрута для данжа, где персонаж уже стоит (после перезапуска/обрыва): (точка, id, имя) по
    ServiceInfo.serviceInstanceId.serviceId - иначе пройденный данж не вставал на откат и бот шёл в него снова
    («на откате», 25.11 11:46/11:48/12:25)."""
    sid = None
    try:
        sid = int(((info or {}).get("serviceInstanceId") or {}).get("serviceId", {}).get("id"))
    except (TypeError, ValueError, AttributeError):
        sid = None
    if sid is None:
        return None, None, "данж, где персонаж уже стоит"
    if find is None:
        from .targets import find_dungeon as find
    item = find(map_id, sid) if map_id is not None else None
    if item:
        return item.get("point"), sid, item.get("name") or f"данж {sid}"
    return None, sid, f"данж {sid}, где персонаж уже стоит"


def left_inside(entry, fight):
    """Бой брошен (застряли, камень не пускает, долго), а связь с полем боя ещё открыта - персонаж в данже.
    Тогда все ходы по карте сервер отклоняет (CommandError#20500), и маршрут дальше не идёт: 24.11 22:27 второй
    бот так «не пустили» 8 данжей подряд. Узел оборвал связь посреди данжа - тоже: персонаж остаётся внутри
    (25.11 04:09 второй бот: обрыв, вход в тот же данж - OTHER_SERVICE_IS_ACTIVE и тишина, 8 «не дошёл»).
    Персонаж погиб (больше RESPAWN_MAX) - не тот случай."""
    if fight is None or entry is None or fight.state != "failed":
        return False
    dropped = entry.state == "failed" and "закрыл связь на поле боя" in (entry.error or "")   # service_closed
    if entry.state != "in_bf" and not dropped:
        return False
    info = entry.service_info
    return isinstance(info, dict) and bool(info.get("hostInfo"))


def walk_progress(tries, left, path):
    """Счёт ходов к точке: (tries, left). Ход, после которого до цели стало ближе, сбрасывает счёт -
    при малом запасе ходов персонаж идёт по 1 узлу, и 33 узла - это 20+ ходов (журнал 24.11 21:18),
    лимит должен ловить только застревание, а не длинную дорогу."""
    n = len(path)
    if left is None or n < left:
        return 1, n
    return tries + 1, left


def is_battlefield(info):
    """ServiceInfo - поле боя (данж)? По типу serviceInstanceId.serviceId.type, как ServiceManager.showService
    клиента; тип не пришёл - по hostInfo (как было раньше)."""
    inst = (info or {}).get("serviceInstanceId") if isinstance(info, dict) else None
    sid = inst.get("serviceId") if isinstance(inst, dict) else None
    typ = sid.get("type") if isinstance(sid, dict) else None
    if typ is not None:
        return enum_id(typ) == enum_id(BATTLEFIELD)
    return bool((info or {}).get("hostInfo"))


def enum_id(value):
    """"Name#5" -> 5, число -> число, иначе None."""
    if isinstance(value, int):
        return value
    try:
        return int(str(value).rsplit("#", 1)[-1])
    except (TypeError, ValueError):
        return None


def _level_enum(plan):
    """Сложность плана пророчества как "DifficultyLevel#N" (для замка отката), None - своя сложность баннера."""
    level = (plan or {}).get("level")
    return prophecy.enum(level) if level in prophecy.LEVEL_IDS else None


def get_service_info(map_id, point, active_quests=()):
    return {"_t": "GetServiceInfo", "activeQuests": [int(q) for q in active_quests],
            "servicePoint": {"_t": "ServiceBindingPoint", "locationId": int(map_id), "servicePoint": point}}


def enter_service(service_id, instance_id=None):
    return {"_t": "EnterServiceCommand", "targetServiceId": service_id, "serviceInstanceId": instance_id}


def auth_session(token, cluster_id, char_id, locale):
    """B2C-вызов авторизации на сервисном узле (ServiceNodeAuthForClientFacade.authSession)."""
    return {"_t": "B2CInvokeMethodCommand", "type": SYNC, "methodId": dict(AUTH_METHOD),
            "arguments": [str(token), {"_t": "ClusterId", "id": enum_id(cluster_id) or 0}, int(char_id),
                          str(locale)]}


def battlefields(banners, taken_quests=()):
    """Баннеры-поля боя, которые клиент показал бы игроку (AMServiceModel.getFilteredServices): с
    requiredQuestPrototypeId - только если квест взят. Ключи (serviceKeys) не проверяем - откажет сервер."""
    taken = {int(q) for q in taken_quests}
    out = []
    for banner in banners or []:
        if not isinstance(banner, dict) or banner.get("serviceType") != BATTLEFIELD:
            continue
        quest = banner.get("requiredQuestPrototypeId")
        if quest is not None and int(quest) not in taken:
            continue
        out.append(banner)
    return out


def pick_battlefield(banners, taken_quests=()):
    found = battlefields(banners, taken_quests)
    return found[0] if found else None


def banner_text(banner):
    """Баннер одной строкой для журнала."""
    if not isinstance(banner, dict):
        return str(banner)
    sid = (banner.get("serviceId") or {}).get("id")
    bf = banner.get("specificDescription") if isinstance(banner.get("specificDescription"), dict) else {}
    bits = [f"{banner.get('name')} id={sid} {banner.get('serviceType')}"]
    if banner.get("requiredQuestPrototypeId") is not None:
        bits.append(f"квест {banner['requiredQuestPrototypeId']}")
    if banner.get("serviceKeys"):
        bits.append(f"ключи {[k.get('itemPrototypeId') for k in banner['serviceKeys'] if isinstance(k, dict)]}")
    if banner.get("activatedLevel"):
        bits.append(f"активирован {banner['activatedLevel']}")
    if cooldowns.banner_lock(banner):
        bits.append(f"на откате ещё {cooldowns.banner_lock(banner) / 60:.0f} мин")
    if bf:
        bits.append(f"{bf.get('difficultyLevel')}, мин.ур.монстров {bf.get('minimalMonsterLevel')}, "
                    f"группа {bf.get('groupBattlefield')}, одиночный {bf.get('strictlySingle')}, "
                    f"монстры {list(bf.get('monsters') or [])[:3]}")
    return "; ".join(bits)


class DungeonEntry:
    """Пошаговый вход в данж. Сообщения основного узла - feed_user, сервисного - feed_service, раз в цикл - tick.

    user - основное соединение (send), connect(host, port) -> сервисное соединение, world - state.World,
    move(path) - отправить ход (уже с учётом запаса ходов), log - журнал.
    """

    def __init__(self, user, connect, world, point, char_id, token, cluster_id, locale, log=print,
                 active_service=None, want_id=None, prophecy=None):
        self.user, self.connect, self.world, self.point = user, connect, world, point
        self.prophecy = prophecy     # ovk/prophecy.Prophecy - сложность за пророчества (None - обычная)
        self.plan = None             # что решили про сложность для self.banner
        self.want_id = want_id       # id данжа (serviceId) - у точки их бывает несколько; None - первый, кто пустит
        self.char_id, self.token, self.cluster_id, self.locale = char_id, token, cluster_id, locale
        self.log = log
        self.service = None          # сервисное соединение
        self.state = "idle"
        self.banner = None
        self.candidates = []         # остальные подходящие баннеры точки - если первый не пустит
        self.service_info = active_service
        self.captcha_level = None
        self.join = None             # BattlefieldJoinReply
        self.content = {}            # BattlefieldContentInfo из AuthSessionResult (фон локации - для картинки боя)
        self.waiting = {}            # seqId -> что ждём ("info", "enter", "auth", "join")
        self.deadline = None
        self.error = None
        self.walk_tries = 0
        self.walk_left = None
        self.connect_tries = 0
        self.retry_at = None
        self.leaving = False         # бой коснулся камня выхода - закрытие узла ожидаемо

    # ---- шаги ----
    def start(self):
        if self.service_info and (self.service_info.get("hostInfo")):
            self.log(f"[данж] персонаж уже в сервисе - подключаюсь к сервисному узлу")
            self._connect_service()
        else:
            self.state = "walk"
            self._walk()

    def _targets(self):
        graph = self.world.graph
        svc = graph.services.get(self.point) if graph else None
        return svc["nodes"] if svc else []

    def _walk(self):
        graph, node = self.world.graph, self.world.map_node
        nodes = self._targets()
        if not nodes:
            return self._fail(f"на карте {self.world.map_id} нет точки {self.point}")
        if node in nodes:
            return self._ask_info()
        if self.world.moving:
            return
        path = graph.path_to_any(node, nodes)
        if path is None:
            return self._fail(f"нет пути {node} -> {self.point}")
        self.walk_tries, self.walk_left = walk_progress(self.walk_tries, self.walk_left, path)
        if self.walk_tries > 10:
            return self._fail(f"не дошёл до {self.point}: 10 ходов без продвижения")
        points = self.world.turn_points[0] if self.world.turn_points else None
        part = graph.reachable(path, node, points)
        if not part:
            # ждём ходы - это не попытка дойти (иначе за 10 проходов цикла «не дошёл»), и в журнал не каждый проход
            self.walk_tries -= 1
            now = time.monotonic()
            if now - getattr(self, "_low_logged", 0.0) > 10.0:
                self._low_logged = now
                self.log(f"[данж] ходов мало ({points:.1f}), жду восстановления" if isinstance(points, (int, float))
                         else "[данж] ходов мало, жду восстановления")
            return
        self.user.send({"_t": "MovementCommand", "path": part})
        self.world.start_move(part[-1])
        self.log(f"[данж] иду к {self.point}: {node} -> {part[-1]} ({len(part)} узлов, "
                 f"ходов {graph.moves(part, node):.1f})")

    def _ask_info(self):
        self.state = "info"
        seq = self.user.send(get_service_info(self.world.map_id, self.point))
        self.waiting[seq] = "info"
        self.deadline = time.monotonic() + STEP_TIMEOUT
        self.log(f"[данж] стою на узле {self.world.map_node} у {self.point} - спрашиваю сервисы точки")

    def _plan(self, banner):
        return self.prophecy.plan(banner) if self.prophecy is not None else None

    def _spend_or_enter(self, banner, plan):
        """Пророчество (если надо) - потом вход. Как клиент: ActivateDifficultyLevelCommand, по ответу - вход."""
        self.banner, self.plan = banner, plan
        if plan and plan.get("why") and not plan.get("activate"):
            self.log(f"[данж] {banner.get('name')}: {plan['why']}")
        if not plan or not plan.get("activate"):
            return self._enter(banner)
        self.state = "prophecy"
        seq = self.user.send(prophecy.activate_command(banner, plan["level"], plan["use_bonus"]))
        self.waiting[seq] = "prophecy"
        self.deadline = time.monotonic() + prophecy.WAIT
        self.log(f"[данж] {banner.get('name')}: трачу {'личное' if plan['use_bonus'] else 'групповое'} пророчество - "
                 f"{prophecy.RU[plan['level']]} сложность ({plan['why']})")

    def _enter(self, banner):
        self.state = "enter"
        self.banner = banner
        seq = self.user.send(enter_service(banner["serviceId"]))
        self.waiting[seq] = "enter"
        self.deadline = time.monotonic() + STEP_TIMEOUT
        self.log(f"[данж] вхожу: {banner.get('name')} (сервис {banner['serviceId'].get('id')})")

    def service_closed(self):
        """Сервисный узел закрыл связь. До ответа на авторизацию - повтор (как с основным узлом: первое
        подключение сервер нередко молча рвёт через ~6 с, повтор проходит)."""
        self.service = None
        if self.state in ("auth", "join") and self.connect_tries < SERVICE_TRIES:
            self.retry_at = time.monotonic() + SERVICE_RETRY_DELAY
            self.deadline = None
            self.log(f"[данж] сервисный узел оборвал молча - повтор через {SERVICE_RETRY_DELAY:.0f} с "
                     f"({self.connect_tries}/{SERVICE_TRIES})")
        elif self.state == "in_bf" and self.leaving:
            self.state = "left"
            self.log("[данж] сервисный узел закрыл связь после камня выхода - вышли из данжа")
        elif self.state == "in_bf":
            self._fail("сервисный узел закрыл связь на поле боя")
        elif self.state in ("auth", "join"):
            self._fail(f"сервисный узел рвёт связь {SERVICE_TRIES} раза подряд")

    def _connect_service(self):
        host = self.service_info["hostInfo"]
        self.state = "auth"
        self.retry_at = None
        self.connect_tries += 1
        self.waiting = {k: v for k, v in self.waiting.items() if not isinstance(k, tuple)}
        try:
            self.service = self.connect(host["publicHostName"], int(host["publicPort"]))
        except OSError as e:
            return self._fail(f"не подключился к сервисному узлу {host.get('publicHostName')}: {e}")
        seq = self.service.send(auth_session(self.token, self.cluster_id, self.char_id, self.locale))
        self.waiting[("s", seq)] = "auth"
        self.deadline = time.monotonic() + STEP_TIMEOUT
        self.log(f"[данж] подключился к сервисному узлу {host['publicHostName']}:{host['publicPort']}, "
                 f"авторизуюсь")

    def _join(self):
        self.state = "join"
        seq = self.service.send({"_t": "BattlefieldJoinCommand"})
        self.waiting[("s", seq)] = "join"
        self.deadline = time.monotonic() + STEP_TIMEOUT

    def _joined(self, reply):
        self.join = reply
        self.state = "in_bf"
        self.deadline = None
        iam = reply.get("iam") or {}
        level = self.captcha_level
        if level is None and self.service_info:
            level = self.service_info.get("captchaLevel")
        if level:
            packet = captcha.build(level)
            self.user.send(packet)
            self.log(f"[данж] капча уровня {packet['captchaLevel']} - отправлено решение (основной узел)")
        self.service.send({"_t": "BattlefieldJoinCompleteCommand"})
        self.log("[данж] НА ПОЛЕ БОЯ: " + describe_join(reply, iam))

    def _fail(self, why):
        self.state, self.error, self.deadline = "failed", why, None
        self.log("[данж] не вышло: " + why)

    # ---- входящие ----
    def _reply_to(self, msg, side):
        key = msg.get("replyOn")
        if key is None:
            return None
        return self.waiting.pop(key if side == "u" else ("s", key), None)

    def feed_user(self, msg):
        """Сообщение основного узла. True - сообщение обработано здесь (дальше его не разбирать)."""
        if not isinstance(msg, dict) or self.state in ("idle", "failed"):
            return False
        t = msg.get("_t")
        what = self._reply_to(msg, "u")
        if what == "prophecy":   # ответ на пророчество: отказ - не беда, входим на обычной
            if t in ("CommandErrorReply", "CommandFailedReply"):
                self.prophecy.fail(self.banner, self.plan["level"], t)
            else:
                self.prophecy.ok(self.banner, self.plan["level"])
            self._enter(self.banner)
            return True
        if t in ("CommandErrorReply", "CommandFailedReply") and what:
            self._fail(f"отказ на шаге {what}: {msg}")
            return True
        if what == "info" and t == "GetServiceInfoReply":
            banners = msg.get("services") or []
            self.log(f"[данж] сервисы точки (доступно {msg.get('enabled')}): {len(banners)}")
            for b in banners:
                self.log("[данж]   - " + banner_text(b))
            self.candidates = battlefields(banners)
            if self.want_id is not None:
                self.candidates = [b for b in self.candidates
                                   if enum_id((b.get("serviceId") or {}).get("id")) == int(self.want_id)]
            # откат - на той сложности, на которой пойдём (пророчество - её, иначе обычная данжа)
            plans = {id(b): self._plan(b) for b in self.candidates}
            lock_of = {id(b): cooldowns.banner_lock(b, _level_enum(plans[id(b)])) for b in self.candidates}
            locked = [(b, lock_of[id(b)]) for b in self.candidates if lock_of[id(b)]]
            if locked and len(locked) == len(self.candidates):
                b, s = min(locked, key=lambda p: p[1])
                self._fail(f"на откате: {b.get('name')} откроется через {s / 60:.0f} мин")
                return True
            self.candidates = [b for b in self.candidates if not lock_of[id(b)]]
            if not msg.get("enabled") or not self.candidates:
                self._fail("на точке нет доступного поля боя (все квестовые или точка закрыта)"
                           if self.want_id is None else f"на точке нет данжа {self.want_id}")
            else:
                b = self.candidates.pop(0)
                self._spend_or_enter(b, plans[id(b)])
            return True
        if what == "enter" and t == "EnterServiceReply":
            rid = enum_id(msg.get("result"))
            self.captcha_level = msg.get("captchaLevel")
            self.log(f"[данж] ответ на вход: {msg.get('result')}, капча {self.captcha_level}")
            if rid not in ENTER_OK and self.candidates:
                self.log(f"[данж] {self.banner.get('name')} не пускает ({ENTER_REASON.get(rid, rid)}) - "
                         f"пробую следующий")
                self._enter(self.candidates.pop(0))
            elif rid not in ENTER_OK:
                self._fail(f"вход отклонён: {ENTER_REASON.get(rid, '?')} ({msg.get('result')})")
            elif self.state == "enter":   # адрес узла (ActiveServiceChangedNotify) может прийти и раньше ответа
                self.state = "wait_service"
                self.deadline = time.monotonic() + STEP_TIMEOUT
            return True
        if t == "ActiveServiceChangedNotify" and self.state in ("enter", "wait_service"):
            info = msg.get("serviceInfo") or {}
            if not info.get("hostInfo"):
                self._fail("сервер сменил сервис без адреса узла (выход на карту?)")
                return True
            self.service_info = info
            if info.get("captchaLevel"):
                self.captcha_level = info.get("captchaLevel")
            self._connect_service()
            return True
        if t == "EnterServiceReply" and self.state == "in_bf":
            return True
        if t == "ActiveServiceChangedNotify" and self.state == "in_bf" and self.leaving \
                and not (msg.get("serviceInfo") or {}).get("hostInfo"):
            self.state = "left"
            self.log("[данж] основной узел: сервис закрыт - вернулись на карту")
            return False
        return False

    def feed_service(self, msg):
        if not isinstance(msg, dict):
            return
        t = msg.get("_t")
        what = self._reply_to(msg, "s")
        if what == "auth":
            result = msg.get("result") if t == "B2CInvocationResult" else None
            if t != "B2CInvocationResult" or msg.get("error") or not (result or {}).get("success"):
                self._fail(f"сервисный узел не принял авторизацию: {t} {msg if t != 'B2CInvocationResult' else result}")
            else:
                self.log("[данж] сервисный узел принял авторизацию")
                self.content = result.get("battlefieldContentInfo") or {}
                self._join()
        elif what == "join":
            if t == "BattlefieldJoinReply":
                self._joined(msg)
            else:
                self._fail(f"вход на поле боя отклонён: {t} {msg}")

    def tick(self):
        """Раз в цикл: продолжить поход, проверить сроки."""
        if self.state == "walk":
            self._walk()
        if self.retry_at and time.monotonic() >= self.retry_at:
            self._connect_service()
        if self.deadline and time.monotonic() > self.deadline and self.state == "prophecy":
            self.waiting = {k: v for k, v in self.waiting.items() if v != "prophecy"}
            self.prophecy.fail(self.banner, self.plan["level"], f"нет ответа за {prophecy.WAIT:.0f} с")
            self._enter(self.banner)
        if self.deadline and time.monotonic() > self.deadline:
            self._fail(f"нет ответа на шаге {self.state} за {STEP_TIMEOUT:.0f} с")

    @property
    def done(self):
        return self.state in ("in_bf", "left", "failed")


def describe_join(reply, iam=None):
    """Коротко о поле боя из BattlefieldJoinReply."""
    iam = iam if iam is not None else (reply.get("iam") or {})
    parts = [f"вид {reply.get('kind')}", f"сложность {reply.get('difficultyLevel')}",
             f"экземпляр {reply.get('instanceId')}",
             f"игроков {len(reply.get('battlefieldPlayers') or [])}",
             f"существ {len(reply.get('characters') or [])}",
             f"препятствий {len(reply.get('obstacles') or [])}", f"трупов {len(reply.get('corpses') or [])}"]
    if isinstance(iam, dict):
        parts.append(f"я: unit {iam.get('unitId')}, x={iam.get('x')} y={iam.get('y')}, уровень {iam.get('level')}, "
                     f"здоровье {iam.get('currentHitPoints')}/{iam.get('maxHitPoints')}")
    return ", ".join(parts)
