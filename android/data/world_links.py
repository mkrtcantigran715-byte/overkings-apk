"""Порталы между картами игры (для фарма без камня телепорта, 2026-11-08).

Взято из таблицы мобильной версии (world.json в apk Хиро, generated 2026-09-17): карта -> [(на какую карту, точка
портала на этой карте)]. Номера карт - info.mapId игры."""

LINKS = {
    1: [(3, '_srv_1')],
    3: [(9, '_srv_1'), (10, '_srv_102'), (6, '_srv_11'), (3, '_srv_119'), (4, '_srv_134'), (3, '_srv_34'), (8, '_srv_43'), (3, '_srv_44'), (3, '_srv_61'), (13, '_srv_74'), (1, '_srv_9'), (7, '_srv_94')],
    4: [(3, '_srv_24'), (5, '_srv_58')],
    5: [(4, '_srv_55')],
    6: [(3, '_srv_82')],
    7: [(3, '_srv_79')],
    8: [(3, '_srv_67')],
    9: [(3, '_srv_66')],
    10: [(11, '_srv_58'), (3, '_srv_60')],
    11: [(12, '_srv_64'), (10, '_srv_65')],
    12: [(11, '_srv_59')],
    13: [(14, '_srv_88'), (3, '_srv_89')],
    14: [(15, '_srv_83'), (13, '_srv_84')],
    15: [(15, '_srv_86'), (15, '_srv_87'), (15, '_srv_88'), (15, '_srv_89'), (15, '_srv_90'), (13, '_srv_91'), (15, '_srv_92'), (14, '_srv_93'), (15, '_srv_94'), (15, '_srv_95')],
}

# Регион бота -> карта игры (WorldCatalog.MAP_NAMES мобильной версии).
REGION_MAP = {"konhobar": 3, "metanoia": 4, "panfobion": 5, "sorian": 10, "ortre": 11, "almeric": 12,
              "vergeland": 13, "harangerfjord": 14, "heimskringla": 15}


def gates(map_id):
    """Порталы карты на неё же (2026-11-22): городские ворота Конхобара (_srv_34, _srv_44, _srv_61, _srv_119) и
    переходы Хеймскрингла. Внутри стен до локации за стеной дороги по карте нет - только через них."""
    return [point for to, point in LINKS.get(map_id, []) if to == map_id]


def route(src, dst):
    """Порталы с карты src до карты dst: [(с карты, на карту, точка портала)], [] - уже там, None - пути нет."""
    if src == dst:
        return []
    prev, queue = {src: None}, [src]
    while queue:
        cur = queue.pop(0)
        for to, point in LINKS.get(cur, []):
            if to in prev:
                continue
            prev[to] = (cur, to, point)
            if to == dst:
                path, hop = [], prev[to]
                while hop:
                    path.insert(0, hop)
                    hop = prev[hop[0]]
                return path
            queue.append(to)
    return None
