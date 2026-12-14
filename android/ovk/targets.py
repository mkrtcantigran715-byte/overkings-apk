"""Каталог целей: данжи и локации -> номера узлов карты.

Данные - в `data/`: `dungeon_catalog.json`, `zone_points.json`, `discovered_services.json` (последний связывает
имя сервиса `_srv_N` с узлами карты, поэтому каталоги становятся пригодны для навигации). Источник - сборы OverBot,
см. `data/ОТКУДА-ЭТО.md`.

Тут только выбор цели и перевод имён в узлы. Сама ходьба - отдельно (навигация по узлам).
"""
import json
import os

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником
import time

DATA = os.path.join(_app_paths.base_dir(), "data")
_cache = {}


def _load(name, default):
    if name not in _cache:
        try:
            with open(os.path.join(DATA, name), encoding="utf-8") as f:
                _cache[name] = json.load(f)
        except (OSError, ValueError):
            _cache[name] = default
    return _cache[name]


def _services():
    """карта -> {имя сервиса: запись}."""
    cache = _cache.get("services_by_point")
    if cache is None:
        cache = {}
        for map_id, items in (_load("discovered_services.json", {}) or {}).items():
            table = {}
            for item in items or []:
                point = item.get("service_point")
                if point:
                    table[point] = item
            cache[map_id] = table
        _cache["services_by_point"] = cache
    return cache


def nodes_for_point(map_id, point):
    """Номера узлов для имени сервиса (`_srv_16`) на карте, [] - неизвестно."""
    item = _services().get(str(map_id), {}).get(point) or {}
    out = []
    for node in item.get("nodes") or []:
        try:
            out.append(int(node))
        except (TypeError, ValueError):
            pass
    return out


def service(map_id, point):
    """Запись сервиса: id, имя, тип, узлы, куда ведёт портал."""
    return _services().get(str(map_id), {}).get(point) or {}


def dungeons(map_id, min_level=None, max_level=None, with_nodes_only=True):
    """Данжи карты: [(запись каталога, [узлы])], по возрастанию уровня."""
    catalog = (_load("dungeon_catalog.json", {}) or {}).get("maps", {}).get(str(map_id)) or {}
    out = []
    for item in catalog.get("dungeons") or []:
        nodes = nodes_for_point(map_id, item.get("point"))
        if with_nodes_only and not nodes:
            continue
        level = item.get("level")
        if min_level is not None and isinstance(level, int) and level < min_level:
            continue
        if max_level is not None and isinstance(level, int) and level > max_level:
            continue
        out.append((item, nodes))
    out.sort(key=lambda pair: (pair[0].get("level") or 0, pair[0].get("name") or ""))
    return out


def find_dungeon(map_id, dungeon_id):
    """Запись каталога данжа по его id (он же serviceId баннера) на карте или None."""
    catalog = (_load("dungeon_catalog.json", {}) or {}).get("maps", {}).get(str(map_id)) or {}
    for item in catalog.get("dungeons") or []:
        if str(item.get("id")) == str(dungeon_id):
            return item
    return None


def teleports(map_id):
    """Точки карты, куда переносит камень телепорта (каталог: teleports)."""
    catalog = (_load("dungeon_catalog.json", {}) or {}).get("maps", {}).get(str(map_id)) or {}
    return list(catalog.get("teleports") or [])


def best_teleport(map_id, items):
    """(точка телепорта, ходов от неё) ближе всего к одному из данжей items (каталог: from), или None."""
    best = None
    for item in items:
        for point, cost in (item.get("from") or {}).items():
            if point in teleports(map_id) and isinstance(cost, (int, float)) and (best is None or cost < best[1]):
                best = (point, float(cost))
    return best


GROUP_SPECS = ("nearest", "all", "bosses")

# «Не фармить локации» - как в старом боте (Overkings-bot-base EFFECT_SKIP, сверено с маршрутом автора OverBot):
# ключ --skip -> (подпись, эффекты каталога). polymorph - «хексящие», hex и blind - «дезориентирующие»;
# «эпические» - данжи с мега-боссом (mega в каталоге).
SKIP = {
    "stun": ("станящая", ("stun",)),
    "slow": ("замедляющая", ("slow",)),
    "knockback": ("отбрасывающая", ("knockback",)),
    "hex": ("хексящая", ("polymorph",)),
    "disorient": ("дезориентирующая", ("hex", "blind")),
    "epic": ("эпическая", ()),
}


def skip_reason(item, skip):
    """Почему данж не брать по набору ключей SKIP, или None."""
    effects = set(item.get("effects") or [])
    for key in skip or ():
        name, eff = SKIP.get(key, ("", ()))
        if (key == "epic" and item.get("mega")) or effects & set(eff):
            return name
    return None


class Route:
    """Какие данжи проходить и в каком порядке.

    spec (ключ --dungeon=):
      nearest      - ближайший данж карты;
      all          - все данжи карты из каталога по очереди, каждый раз ближайший из ещё не пройденных;
      bosses       - то же, но только данжи с боссом (в каталоге непустой bosses);
      список через запятую из `_srv_N` (точка) и/или id данжа (`1626`) - по порядку.
    repeat - по кругу, пока есть время; иначе каждый пункт один раз.
    Данж, который сервер не пустил (закрыт, нужен ключ, квест), из маршрута выбывает до конца запуска.

    next(map_id, node, path_cost) -> (точка, id данжа или None, имя) | None; path_cost(nodes) -> ходов или None.
    """

    def __init__(self, spec, repeat=False, skip=(), blocked=None):
        self.blocked = blocked or (lambda _id: False)   # id данжа -> на откате (ovk/cooldowns.py)
        self.spec = (spec or "nearest").strip()
        self.repeat = repeat
        self.skip = set(skip)  # ключи SKIP: какие данжи не брать (только для nearest/all/bosses; явно названный -
        #                        берём, раз его выбрали)
        self.items = [] if self.spec in GROUP_SPECS else [s.strip() for s in self.spec.split(",") if s.strip()]
        self.pos = 0
        self.done = set()     # пройдено в этом круге (для all)
        self.bad = set()      # (точка, id) - не пускает
        self.unreachable = set()   # имена данжей, до которых с карты нет пути (даже через переходы)
        self.runs = 0
        self.laps = 0         # сколько раз круг пройден целиком (для статистики)

    def _resolve(self, map_id, token):
        if token.startswith("_srv_"):
            return token, None, token
        item = find_dungeon(map_id, token)
        if item is None:
            return None
        return item.get("point"), int(item["id"]), item.get("name") or token

    def next(self, map_id, node, path_cost):
        if self.runs and not self.repeat and self.spec == "nearest":
            return None
        if self.spec in GROUP_SPECS:
            each = self.spec != "nearest"     # all / bosses: каждый данж по разу за круг
            best = None
            for item, nodes in dungeons(map_id):
                key = (item.get("point"), int(item["id"]))
                if self.spec == "bosses" and not item.get("bosses"):
                    continue
                if key in self.bad or (each and key in self.done) or skip_reason(item, self.skip):
                    continue
                if self.blocked(key[1]):
                    continue
                cost = 0.0 if node in nodes else path_cost(nodes)
                if cost is None:
                    self.unreachable.add(item.get("name") or str(key[1]))   # журнал: чтобы не молча
                    continue
                if best is None or cost < best[0]:
                    best = (cost, item)
            if best is None and each and self.repeat and self.done:
                self.done.clear()
                self.laps += 1
                return self.next(map_id, node, path_cost)
            if best is None:
                return None
            item = best[1]   # всегда конкретный данж: у точки их бывает несколько, и фильтр - по данжу
            return item.get("point"), int(item["id"]), item.get("name")
        for _ in range(len(self.items)):
            if self.pos >= len(self.items):
                if not self.repeat:
                    return None
                self.pos = 0
            token = self.items[self.pos]
            self.pos += 1
            got = self._resolve(map_id, token)
            if got and (got[0], got[1]) not in self.bad and not self.blocked(got[1]):
                return got
        return None

    def finished(self, point, dungeon_id):
        self.runs += 1
        if dungeon_id is not None:
            self.done.add((point, dungeon_id))

    def failed(self, point, dungeon_id):
        self.bad.add((point, dungeon_id))


RESTORE_MAX_AGE = 4 * 3600.0   # с: сохранённый круг регионов старше - не продолжаем (откаты уже сошли)
WAIT_MAX = 3000.0  # с: открытых нет - ждать ближайший в игре не дольше (дольше - бот выходит и ждёт снаружи)


class Farm:
    """Весь план запуска: регионы по порядку (как «Маршрут» старого бота), в каждом - данжи по Route.

    Без регионов - один Route на текущей карте (repeat - по кругу). С регионами: на каждой карте маршрут данжей
    проходится один раз, потом переход в следующий регион; repeat - после последнего снова первый.
    next(...) -> ("dungeon", (точка, id, имя)) | ("travel", карта) | ("done", почему).
    """

    def __init__(self, spec, repeat=False, skip=(), regions=(), blocked=None, left=None, wait_max=WAIT_MAX):
        self.spec, self.repeat, self.skip, self.blocked = spec, repeat, set(skip), blocked
        # умный маршрут: left(id данжа) -> сколько секунд ещё откат (0 - открыт). Есть left - регион, где всё на
        # откате, пропускаем без перехода; открытых нигде нет - ("wait", ...) к тому, что откроется раньше всех.
        self.left, self.wait_max = left, wait_max
        self.regions = [int(r) for r in regions or ()]
        self.idx = 0
        self.route = None if self.regions else Route(spec, repeat, skip, blocked)
        self.route_map = None
        self.runs = 0
        self.empty = 0           # регионов подряд, где делать было нечего (или не дошли)
        self.bad_regions = set()
        self.unreachable = set()  # (карта, имя данжа) - пути нет; probe_login пишет новые в журнал
        self._laps = 0           # кругов маршрута регионов
        self.waiting = None      # (карта, точка, id, имя, секунд) - ждём отката этого данжа
        self._started = False    # первый next() - начать круг с региона, где стоит персонаж

    @property
    def laps(self):
        """Сколько кругов пройдено целиком: маршрут регионов или (без регионов) данжи карты."""
        return self._laps if self.regions else (self.route.laps if self.route else 0)

    def next(self, map_id, node, path_cost):
        """("dungeon", (точка, id, имя)) | ("travel", карта) | ("wait", (карта, точка, id, имя, секунд)) | ("done", почему)."""
        if self.waiting is not None:
            w = self._refresh_wait(self.waiting)
            if w is not None and w[4] > 0:
                self.waiting = w
                return "wait", w
            self.waiting = None          # открылся (или пропал) - дальше обычным порядком, начиная с его региона
            if w is not None and w[0] in self.regions:
                self.idx, self.empty, self.route = self.regions.index(w[0]), 0, None
        if not self.regions:
            got = self.route.next(map_id, node, path_cost)
            self.unreachable.update((map_id, n) for n in self.route.unreachable)
            return ("dungeon", got) if got else self._done(map_id, f"маршрут «{self.spec}» пройден")
        if not self._started:
            # 25.11: после перезапуска бот из Панфобиона (регион 5 из 3,4,5) шёл в Конхобар - круг начинался всегда
            # с первого региона. Персонаж уже в регионе маршрута - круг продолжаем с него (пусто - дальше по кругу).
            self._started = True
            if map_id in self.regions:
                self.idx = self.regions.index(map_id)
        while True:
            if self.empty >= len(self.regions):
                return self._done(map_id, "ни в одном регионе маршрута не осталось доступных данжей")
            if self.idx >= len(self.regions):
                if not self.repeat:
                    return "done", "маршрут регионов пройден"
                self.idx = 0
                self._laps += 1
            want = self.regions[self.idx]
            if want in self.bad_regions:
                self._advance(empty=True)
                continue
            if map_id != want and self.left is not None and not self.open_in(want):
                self._advance(empty=True)    # там всё на откате - не ходим зря
                continue
            if map_id != want:
                return "travel", want
            if self.route is None or self.route_map != want:
                self.route, self.route_map = Route(self.spec, False, self.skip, self.blocked), want
            got = self.route.next(map_id, node, path_cost)
            self.unreachable.update((map_id, n) for n in self.route.unreachable)
            if got:
                self.empty = 0
                return "dungeon", got
            self._advance(empty=self.route.runs == 0)

    def _advance(self, empty):
        self.empty = self.empty + 1 if empty else 0
        self.idx += 1
        self.route = None

    # ---- умный маршрут (откаты) ----
    def _pool(self, map_id):
        """Данжи карты, которые план берёт: (предмет каталога)."""
        if self.spec not in GROUP_SPECS:
            out = []
            for token in self.spec.split(","):
                item = find_dungeon(map_id, token.strip()) if token.strip() else None
                if item is not None:
                    out.append(item)
            return out
        return [item for item, _nodes in dungeons(map_id)
                if not (self.spec == "bosses" and not item.get("bosses")) and not skip_reason(item, self.skip)]

    def _is_bad(self, map_id, item):
        r = self.route
        bad_map = self.route_map if self.regions else map_id
        return r is not None and bad_map == map_id and (item.get("point"), int(item["id"])) in r.bad

    def progress(self, map_id):
        """(пройдено, всего) данжей плана на карте для окна: всего - кого план берёт (кроме тех, куда не пускает
        или не дойти), пройдено - из них на откате. None - не знаем (нет карты / отката)."""
        if map_id is None or self.left is None:
            return None
        bad = self.route.bad if self.route is not None else set()
        cut = {n for m, n in self.unreachable if m == map_id}
        pool = [item for item in self._pool(map_id)
                if (item.get("point"), int(item["id"])) not in bad and item.get("name") not in cut]
        done = sum(1 for item in pool if self.left(int(item["id"])) > 0)
        return done, len(pool)

    def open_in(self, map_id):
        """Есть ли на карте данж плана, который не на откате."""
        return any(self.left(int(item["id"])) <= 0 for item in self._pool(map_id))

    def soonest(self, map_id=None):
        """Данж плана, у которого откат кончится раньше всех: (карта, точка, id, имя, секунд) или None."""
        maps = [m for m in self.regions if m not in self.bad_regions] if self.regions else [map_id]
        best = None
        for m in maps:
            if m is None:
                continue
            for item in self._pool(m):
                if self._is_bad(m, item):
                    continue
                sec = self.left(int(item["id"]))
                if sec > 0 and (best is None or sec < best[4]):
                    best = (m, item.get("point"), int(item["id"]), item.get("name"), sec)
        return best

    def _refresh_wait(self, w):
        return (*w[:4], self.left(w[2])) if self.left is not None else None

    def _done(self, map_id, why):
        if self.left is not None and self.repeat:
            w = self.soonest(map_id)
            if w is not None and w[4] <= self.wait_max:
                self.waiting = w
                return "wait", w
        return "done", why

    def candidates(self, map_id):
        """Данжи карты, которые этот план стал бы проходить (для выбора точки телепорта)."""
        found = find_dungeon(map_id, self.spec)
        if found is not None:
            return [found]
        out = []
        for item, _nodes in dungeons(map_id):
            if self.spec == "bosses" and not item.get("bosses"):
                continue
            if skip_reason(item, self.skip):
                continue
            out.append(item)
        return out

    def travel_failed(self, region):
        """Не дошли до региона - в этом запуске его больше не пробуем."""
        self.bad_regions.add(int(region))
        self._advance(empty=True)

    def finished(self, point, dungeon_id):
        self.runs += 1
        if self.route is not None:
            self.route.finished(point, dungeon_id)

    def failed(self, point, dungeon_id):
        if self.route is not None:
            self.route.failed(point, dungeon_id)

    # ---- круг регионов переживает перезапуск ----
    # 25.11: бот 1 с 04:33 до 15:47 не выходил из Сориана: 57 данжей - круг ~3 ч, откат ~2 ч, а пройденные в
    # регионе бот помнил только в памяти - каждый перезапуск (сторож, окно) начинал регион заново, и открывшиеся
    # снова данжи брались по второму разу. Теперь: какой регион и что в нём пройдено - в файле слота.
    def snapshot(self, now=None):
        if not self.regions:
            return None
        r = self.route if self.route is not None and self.route_map is not None else None
        return {"regions": self.regions, "spec": self.spec, "idx": self.idx,
                "map": self.route_map if r is not None else None,
                "done": sorted(([p, i] for p, i in (r.done if r is not None else ()) if i is not None), key=str),
                "at": now if now is not None else time.time()}

    def route_changed(self, snap):
        """Сохранённый круг - от другого маршрута (порядок или состав регионов поменяли в окне)."""
        return isinstance(snap, dict) and bool(snap.get("regions")) and bool(self.regions) \
            and snap.get("regions") != self.regions

    def start_first(self):
        """Круг - с первого региона маршрута, а не с того, где стоит персонаж (маршрут только что изменили:
        25.11 пользователь поставил Вергеланд первым, а бот, стоя в Ортрэ, продолжил с Ортрэ)."""
        self.idx, self._started, self.route = 0, True, None

    def restore(self, snap, now=None, max_age=RESTORE_MAX_AGE):
        """True - продолжаем круг с сохранённого места."""
        now = now if now is not None else time.time()
        if not isinstance(snap, dict) or not self.regions:
            return False
        if snap.get("regions") != self.regions or snap.get("spec") != self.spec:
            return False
        if now - float(snap.get("at") or 0) > max_age:
            return False
        idx = snap.get("idx")
        if not isinstance(idx, int) or not 0 <= idx < len(self.regions):
            return False
        self.idx, self._started = idx, True
        m = snap.get("map")
        if m == self.regions[idx] and snap.get("done"):
            self.route, self.route_map = Route(self.spec, False, self.skip, self.blocked), m
            self.route.done = {(p, int(i)) for p, i in snap["done"]}
            self.route.runs = len(self.route.done)
        return True


def zone(name):
    """Локация по имени (`sorian_loc3`): (карта, [узлы]) или (None, [])."""
    entry = (_load("zone_points.json", {}) or {}).get(name)
    if not entry:
        return None, []
    map_id, point = entry[0], entry[1]
    return int(map_id), nodes_for_point(map_id, point)


def _world_links():
    """Модуль data/world_links.py (порталы, регионы), загружается один раз."""
    module = _cache.get("wl_module")
    if module is None:
        import importlib.util
        path = os.path.join(DATA, "world_links.py")
        spec = importlib.util.spec_from_file_location("world_links", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _cache["wl_module"] = module
    return module


def map_of_region(region):
    """Карта по ключу региона (`sorian` -> 10)."""
    return _world_links().REGION_MAP.get(region)


def route(src_map, dst_map):
    """Маршрут порталами между картами: [(откуда, куда, точка)]."""
    return _world_links().route(src_map, dst_map)


def gates(map_id):
    """Точки ворот/переходов внутри самой карты (без смены карты)."""
    return _world_links().gates(map_id)
