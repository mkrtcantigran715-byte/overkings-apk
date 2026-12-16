"""Граф карты мира: узлы, рёбра, точки сервисов - как у клиента (map2/model/AMInfo.as).

Откуда граф. Сервер его НЕ присылает: в EnterRegionNotify.map (AdvMap) только id карты, имя и servicePoints.
Клиент (map2/controller/LoadAMInfoCMD.as) качает XML карты со статического сервера:
    resourceURL + "/configs/advmaps/" + mapId + ".compressed?v=<версия>"
resourceURL = https://www.overkings.ru/dresources (Shell.as мобильной оболочки, SERVER_DEFAULTS.resourceUrl).
Файл - zlib, внутри XML:
    <data mapId pathColor><animations/>
      <edges><edge srcId destId/>...</edges>
      <nodes><node id x y/>...</nodes>
      <services><servicePoint id="_srv_N" x y width height><nodes><node id/></nodes></servicePoint>...</services>
    </data>
Проверено 23.11.2026: 11.compressed с сервера байт в байт совпал с кэшем клиента
(%APPDATA%\\overkings\\Local Store\\cache\\XMLResourceId_mapXML11).

Как клиент ищет путь (ru/bdirect/geom/graph/FastGraph.as, map2/model/AMPathFinder.as):
  * рёбра неориентированные (edgesOf отдаёт ребро обоим концам);
  * вес ребра - евклидово расстояние между узлами;
  * кратчайший путь (Bellman-Ford; у нас Дейкстра - веса положительные, ответ тот же по длине);
  * MovementCommand.path = конец каждого ребра пути, БЕЗ стартового узла (JustMoveToServiceCMD.as);
  * к сервису - ближайший по длине пути из его узлов (findPathToService).
Ограничение хода: getReachiblePath режет путь, когда длина * 0.02 больше запаса ходов - учесть в ходьбе.

Скачанные карты кладутся в data/advmaps/<id>.xml (уже распакованные), повторно не качаются.
"""
import heapq
import math
import os
import ssl

import app_paths as _app_paths   # папка бота: рядом с exe или с исходником
import urllib.request
import xml.etree.ElementTree as ET
import zlib

RESOURCE_URL = "https://www.overkings.ru/dresources"
ADVMAP_PATH = "/configs/advmaps/"
CACHE_DIR = os.path.join(_app_paths.base_dir(), "data", "advmaps")
# Как site_auth: запрос неотличим от клиента игры.
UA = "Mozilla/5.0 (Windows; U; ru-RU) AppleWebKit/533.19.4 (KHTML, like Gecko) AdobeAIR/51.1"
REFERER = "app:/desktop-2.0.11.swf"
MOVE_COST = 0.02      # AMPathFinder.getReachiblePath: ходы = длина пути * 0.02
TIMEOUT = 30

_maps = {}


def map_url(map_id):
    return f"{RESOURCE_URL}{ADVMAP_PATH}{int(map_id)}.compressed"


def _opener():
    """HTTPS-открывалка с проверкой сертификата по своему cacert.pem (как ovk/site_auth.py).

    Встроенный в Python store сертификатов на Android и в собранном exe недоступен:
    urllib по умолчанию падает с CERTIFICATE_VERIFY_FAILED и карта не скачивается.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    ctx = None
    for folder in (_app_paths.base_dir(), here, os.path.dirname(here)):
        path = os.path.join(folder, "cacert.pem")
        if os.path.exists(path):
            ctx = ssl.create_default_context(cafile=path)
            break
    if ctx is None:
        try:
            import certifi
            ctx = ssl.create_default_context(cafile=certifi.where())
        except Exception:
            ctx = ssl.create_default_context()
    return urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))


def download(map_id, opener=None):
    """Скачать и распаковать XML карты (bytes)."""
    req = urllib.request.Request(map_url(map_id), headers={"User-Agent": UA, "Referer": REFERER})
    raw = (opener or _opener()).open(req, timeout=TIMEOUT).read()
    return zlib.decompress(raw)


def xml_path(map_id):
    return os.path.join(CACHE_DIR, f"{int(map_id)}.xml")


def load(map_id, refresh=False, opener=None):
    """AdvMapGraph карты: из data/advmaps, при отсутствии (или refresh) - с сервера ресурсов."""
    map_id = int(map_id)
    if not refresh and map_id in _maps:
        return _maps[map_id]
    path = xml_path(map_id)
    if refresh or not os.path.exists(path):
        data = download(map_id, opener)
        os.makedirs(CACHE_DIR, exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"   # кэш общий для всех аккаунтов
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    else:
        with open(path, "rb") as f:
            data = f.read()
    graph = AdvMapGraph.from_xml(data)
    _maps[map_id] = graph
    return graph


class AdvMapGraph:
    def __init__(self, map_id, nodes, edges, services):
        self.map_id = map_id
        self.nodes = nodes          # id -> (x, y)
        self.edges = edges          # [(src, dst)] как в файле
        self.services = services    # "_srv_N" -> {"x", "y", "width", "height", "nodes": [id]}
        self.adj = {}               # id -> {сосед: длина}
        for src, dst in edges:
            if src not in nodes or dst not in nodes:
                continue            # ребро на несуществующий узел клиент тоже не сможет пройти
            w = self.dist(src, dst)
            self.adj.setdefault(src, {})[dst] = w
            self.adj.setdefault(dst, {})[src] = w

    @classmethod
    def from_xml(cls, data):
        root = ET.fromstring(data)
        nodes = {}
        for el in root.findall("./nodes/node"):
            nodes[int(el.get("id"))] = (float(el.get("x")), float(el.get("y")))
        edges = [(int(el.get("srcId")), int(el.get("destId"))) for el in root.findall("./edges/edge")]
        services = {}
        for el in root.findall("./services/servicePoint"):
            services[el.get("id")] = {
                "x": int(el.get("x") or 0), "y": int(el.get("y") or 0),
                "width": int(el.get("width") or 0), "height": int(el.get("height") or 0),
                "nodes": [int(n.get("id")) for n in el.findall("./nodes/node")]}
        return cls(int(root.get("mapId")), nodes, edges, services)

    # ---- геометрия ----
    def dist(self, a, b):
        (x1, y1), (x2, y2) = self.nodes[a], self.nodes[b]
        return math.hypot(x2 - x1, y2 - y1)

    def neighbors(self, node):
        return sorted(self.adj.get(int(node), {}))

    def node_at(self, x, y, tolerance=1.0):
        """Узел по координатам (позиция в UpdateCharPositionNotify приходит точками x/y), None - нет такого."""
        best, best_d = None, tolerance
        for nid, (nx, ny) in self.nodes.items():
            d = math.hypot(nx - x, ny - y)
            if d <= best_d:
                best, best_d = nid, d
        return best

    def length(self, path, start=None):
        """Длина пути; path - как в MovementCommand (без старта), start - откуда."""
        seq = ([int(start)] if start is not None else []) + [int(n) for n in path]
        return sum(self.dist(a, b) for a, b in zip(seq, seq[1:]))

    def moves(self, path, start=None):
        """Сколько ходов съест путь (как клиент: длина * 0.02)."""
        return self.length(path, start) * MOVE_COST

    def reachable(self, path, start, turn_points):
        """Часть пути, на которую хватит ходов - как AMPathFinder.getReachiblePath: идём по рёбрам, пока
        накопленная длина * 0.02 не превысит запас. turn_points None - запас неизвестен, путь целиком."""
        if turn_points is None:
            return list(path)
        out, total, prev = [], 0.0, int(start)
        for node in path:
            total += self.dist(prev, int(node))
            if total * MOVE_COST > turn_points:
                break
            out.append(int(node))
            prev = int(node)
        return out

    # ---- поиск пути ----
    def _dijkstra(self, src, targets):
        targets = set(targets)
        best = {src: 0.0}
        prev = {}
        heap = [(0.0, src)]
        while heap:
            d, u = heapq.heappop(heap)
            if d > best.get(u, math.inf):
                continue
            if u in targets:
                path = [u]
                while path[-1] != src:
                    path.append(prev[path[-1]])
                path.reverse()
                return path[1:], d
            for v, w in self.adj.get(u, {}).items():
                nd = d + w
                if nd < best.get(v, math.inf):
                    best[v], prev[v] = nd, u
                    heapq.heappush(heap, (nd, v))
        return None, math.inf

    def path(self, src, dst):
        """Кратчайший путь src -> dst для MovementCommand.path (без src). [] - уже на месте, None - нет пути."""
        src, dst = int(src), int(dst)
        if src == dst:
            return []
        if src not in self.adj or dst not in self.adj:
            return None
        return self._dijkstra(src, [dst])[0]

    def path_to_any(self, src, targets):
        """Путь к ближайшему (по длине) из узлов - как findPathToService. [] - уже стоим на одном из них."""
        src = int(src)
        targets = [int(t) for t in targets]
        if src in targets:
            return []
        if src not in self.adj:
            return None
        return self._dijkstra(src, [t for t in targets if t in self.adj])[0]

    def path_to_service(self, src, service_id):
        """Путь к точке сервиса `_srv_N` по узлам из XML карты."""
        svc = self.services.get(service_id)
        return self.path_to_any(src, svc["nodes"]) if svc and svc["nodes"] else None

    def components(self):
        """Сколько несвязанных кусков у графа (для проверки данных)."""
        seen, count = set(), 0
        for start in self.adj:
            if start in seen:
                continue
            count += 1
            stack = [start]
            while stack:
                u = stack.pop()
                if u in seen:
                    continue
                seen.add(u)
                stack.extend(self.adj[u])
        return count

    def __repr__(self):
        return (f"AdvMapGraph(map={self.map_id}, nodes={len(self.nodes)}, edges={len(self.edges)}, "
                f"services={len(self.services)})")


if __name__ == "__main__":
    # python -m ovk.advmap 1 [узел [узел-цель]] [--refresh]
    import sys
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    g = load(args[0] if args else 1, refresh="--refresh" in sys.argv)
    print(g, "кусков графа:", g.components())
    if len(args) >= 2:
        print(f"соседи {args[1]}:", g.neighbors(args[1]))
    if len(args) >= 3:
        p = g.path(args[1], args[2])
        print(f"путь {args[1]} -> {args[2]}:", p,
              "" if p is None else f"(длина {g.length(p, args[1]):.0f}, ходов {g.moves(p, args[1]):.1f})")
