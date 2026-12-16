"""Названия регионов и карт по-русски.

Сервер в EnterRegionNotify присылает не имя, а ключ текста: regionName "loc.1.region.7". Клиент берёт подпись из
реестра текстов (кэш клиента XMLResourceId_resources...: <text id="loc.1.region.7">Окрестности Бервиля</text>,
<text id="loc.1.name">Бервил[ь/я/ю/ь/ем/е]</text> - в скобках падежные окончания, берём первое).
Кэша нет (клиент не ставили) - запасная таблица data/region_names.json, снятая с реестра.
"""
import json
import os
import re
import zlib

CACHE = os.path.join(os.environ.get("APPDATA", ""), "overkings", "Local Store", "cache")
PREFIX = "XMLResourceId_resourcesXMLVersion_version_"
import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
FALLBACK = os.path.join(HERE, "data", "region_names.json")
TEXT_RE = re.compile(r'<text id="(loc\.\d+\.(?:region\.\d+|name))"[^>]*>([^<]*)<')
FORMS_RE = re.compile(r"\[([^\]]*)\]")

_TEXTS = None


def _registry():
    try:
        files = [f for f in os.listdir(CACHE) if f.startswith(PREFIX)]
    except OSError:
        return {}
    if not files:
        return {}
    latest = max(files, key=lambda f: os.path.getmtime(os.path.join(CACHE, f)))
    try:
        with open(os.path.join(CACHE, latest), "rb") as f:
            data = f.read()
    except OSError:
        return {}
    try:
        data = zlib.decompress(data)
    except zlib.error:
        pass
    return parse(data.decode("utf-8", "replace"))


def parse(text):
    return {k: v.strip() for k, v in TEXT_RE.findall(text) if v.strip()}


def texts():
    global _TEXTS
    if _TEXTS is None:
        out = {}
        try:
            with open(FALLBACK, encoding="utf-8") as f:
                out.update(json.load(f))
        except (OSError, ValueError):
            pass
        out.update(_registry())
        _TEXTS = out
    return _TEXTS


def nominative(s):
    """«Бервил[ь/я/ю/ь/ем/е]» -> «Бервиль», «Сориан[/а/у//ом/е]» -> «Сориан»."""
    return FORMS_RE.sub(lambda m: m.group(1).split("/")[0], s or "").strip()


def region(key):
    """Ключ региона ("loc.1.region.7") -> «Окрестности Бервиля»; не нашли - сам ключ."""
    if not key:
        return None
    return texts().get(str(key)) or str(key)


def map_name(map_id):
    if map_id is None:
        return None
    name = texts().get(f"loc.{map_id}.name")
    if name:
        return nominative(name)
    from .farm_stats import REGION_NAMES
    return REGION_NAMES.get(int(map_id)) if str(map_id).lstrip("-").isdigit() else None


def where(map_id, key):
    """«Окрестности Бервиля (Бервиль, карта 1)» - для журнала и окна."""
    reg = region(key)
    mp = map_name(map_id)
    tail = ", ".join(x for x in (mp, f"карта {map_id}" if map_id is not None else None) if x)
    if reg and tail:
        return f"{reg} ({tail})"
    return reg or tail or "?"
