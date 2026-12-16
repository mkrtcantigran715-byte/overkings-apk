"""Переходы внутри одной карты: путь, когда пешком по дорогам не дойти.

Дороги карты (data/advmaps/<карта>.xml) бывают разбиты на несвязные участки: Конхобар (карта 3) - 4 участка, город
в центре, восток, запад и юг. С участка на участок клиент ходит через портал той же карты (ServiceType 105,
destinationMapId - эта же карта или пусто): точка `_srv_N`, у которой узлы есть на обоих участках (мост, ворота).
Вход - как в портал на другую карту (ovk/travel.py): дойти до узла точки на своём участке, GetServiceInfo,
GetPortalInfo, EnterServiceCommand; сервер ставит персонажа на узел той же точки на другом участке.

25.11 второй бот в Конхобаре прошёл 20 данжей с боссами из 33: 13 остальных - на западном участке, путь до них
считался «нет» и маршрут молча их пропускал. Вживую переход внутри карты ещё не проверен.
"""
import heapq
import json
import math
import os

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником

from .advmap import MOVE_COST

ROOT = _app_paths.base_dir()
SERVICES_FILE = os.path.join(ROOT, "data", "discovered_services.json")
PORTAL_TYPE = 105
PASS_COST = 250.0          # длина (пикс. карты) за проход переходом - ~5 ходов: не лезть в переход ради мелочи

_services = {}
_comp = {}
BROKEN = set()             # (карта, точка) - переход не пустил / не перенёс: в этом запуске им не ходим


def mark_broken(map_id, sid):
    BROKEN.add((str(map_id), sid))


def _discovered():
    if "all" not in _services:
        try:
            with open(SERVICES_FILE, encoding="utf-8") as f:
                _services["all"] = json.load(f)
        except (OSError, ValueError):
            _services["all"] = {}
    return _services["all"]


def components(g):
    """{узел: номер участка} - связные куски дорог карты (кэш на граф)."""
    key = id(g)
    got = _comp.get(key)
    if got is not None and got[0] is g:
        return got[1]
    comp, cid = {}, 0
    for n in g.nodes:
        if n in comp:
            continue
        comp[n] = cid
        stack = [n]
        while stack:
            u = stack.pop()
            for v in g.adj.get(u, {}):
                if v not in comp:
                    comp[v] = cid
                    stack.append(v)
        cid += 1
    _comp[key] = (g, comp)
    return comp


def passages(g, map_id, services=None):
    """[(точка, [узлы])] - переходы карты: портал этой же карты (или без карты назначения), узлы которого стоят
    на разных участках дорог. services - как data/discovered_services.json (для тестов)."""
    if g is None:
        return []
    comp = components(g)
    data = services if services is not None else _discovered()
    out, seen = [], set()
    for s in data.get(str(map_id)) or []:
        if s.get("service_type") != PORTAL_TYPE or s.get("dest_map") not in (None, map_id, str(map_id)):
            continue
        sid = s.get("service_point")
        if (str(map_id), sid) in BROKEN:
            continue
        svc = g.services.get(sid) or {}
        nodes = [int(n) for n in (svc.get("nodes") or s.get("nodes") or []) if int(n) in comp]
        if sid in seen or len({comp[n] for n in nodes}) < 2:
            continue
        seen.add(sid)
        out.append((sid, nodes))
    return out


def plan(g, map_id, src, targets, services=None):
    """Путь до ближайшего из узлов targets с переходами: (шаги, ходов) или None.
    Шаги: ("walk", [узлы без старта]) и ("pass", точка, узел входа, узел выхода). Пешком без переходов дойти
    можно - шаги без "pass" (как graph.path_to_any)."""
    if g is None or src is None:
        return None
    src = int(src)
    targets = {int(t) for t in targets}
    if src not in g.nodes:
        return None
    if src in targets:
        return [], 0.0
    links = {}                     # узел -> [(узел на другом участке, точка)]
    comp = components(g)
    for sid, nodes in passages(g, map_id, services):
        for a in nodes:
            for b in nodes:
                if comp[a] != comp[b]:
                    links.setdefault(a, []).append((b, sid))
    best, prev = {src: 0.0}, {}
    heap = [(0.0, src)]
    end = None
    while heap:
        d, u = heapq.heappop(heap)
        if d > best.get(u, math.inf):
            continue
        if u in targets:
            end = u
            break
        steps = [(v, w, None) for v, w in g.adj.get(u, {}).items()]
        steps += [(v, PASS_COST, sid) for v, sid in links.get(u, [])]
        for v, w, sid in steps:
            nd = d + w
            if nd < best.get(v, math.inf):
                best[v], prev[v] = nd, (u, sid)
                heapq.heappush(heap, (nd, v))
    if end is None:
        return None
    chain = []
    n = end
    while n != src:
        u, sid = prev[n]
        chain.append((u, n, sid))
        n = u
    chain.reverse()
    legs, walk = [], []
    for u, v, sid in chain:
        if sid is None:
            walk.append(v)
            continue
        if walk:
            legs.append(("walk", walk))
            walk = []
        legs.append(("pass", sid, u, v))
    if walk:
        legs.append(("walk", walk))
    return legs, best[end] * MOVE_COST


def first_pass(g, map_id, src, targets, services=None):
    """Первый переход на пути к targets: (точка, узлы точки на моём участке, узлы на участке за переходом) или
    None (переход не нужен или пути нет вовсе)."""
    got = plan(g, map_id, src, targets, services)
    if not got:
        return None
    for leg in got[0]:
        if leg[0] == "pass":
            comp = components(g)
            here, there = comp[leg[2]], comp[leg[3]]
            nodes = next((ns for sid, ns in passages(g, map_id, services) if sid == leg[1]), [])
            return leg[1], [n for n in nodes if comp[n] == here], [n for n in nodes if comp[n] == there]
    return None


def cost(g, map_id, src, targets, services=None):
    """Ходов до ближайшего из targets: пешком, а нет пути - через переходы. None - никак."""
    if g is None or src is None:
        return None
    path = g.path_to_any(src, targets)
    if path is not None:
        return g.moves(path, src)
    got = plan(g, map_id, src, targets, services)
    return None if got is None else got[1]
