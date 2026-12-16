"""Свои правила для предметов во вкладке «Постфарм» (2026-11-22, пользователь: «бот не должен продавать какой-то
предмет, а я не могу сам добавить его в исключение - дай выбирать, что продавать, а что в банк, и кнопку «по
умолчанию», чтобы всё было как обычно»).

Правило - по названию предмета: "sell" (продавать), "bank" (в банк), "keep" (не трогать, оставить в сумке).
Нет правила - бот решает сам, как раньше (_next_to_sell / _next_to_deposit в bot.py). «По умолчанию» = правил нет.

Список предметов бот собирает сам из игры: всё, что мост показал в сумке (название, флаги игры, номер картинки),
плюс названия из журналов (что бот раньше продавал и клал в банк). Список общий для всех вкладок (items_seen.json
рядом с ботом), картинки - item_icons\\<номер>.png (их отдаёт игра через мост, команда "icons").
"""
import base64
import glob
import json
import os
import re
import threading
import time

RULES = ("sell", "bank", "keep")
LABELS = {"auto": "Авто", "sell": "Продавать", "bank": "В банк", "keep": "Не трогать"}
CATALOG_FILE = "items_seen.json"
ICON_DIR = "item_icons"
FLAG_KEYS = ("sellable", "bankable", "price", "junk", "slot", "consumable", "rarity", "costume", "set", "stack",
             "potion", "quest", "teleport", "money", "ability", "charmed", "lottery", "recipe", "craft")

# Разделы окна (2026-11-22, пользователь: «вещи, которые носят персонажи, не нужны - нужны ресурсы, зелья,
# пророчества и т.д.»). Раздел - по ячейке предмета в игре (SlotType), пророчества/сундуки/кристаллы - по названию.
CATEGORIES = (("resource", "Ресурсы"), ("potion", "Зелья"), ("prophecy", "Пророчества"), ("chest", "Сундуки"),
              ("crystal", "Кристаллы"), ("recipe", "Рецепты"), ("other", "Прочее"), ("gear", "Снаряжение"))
CATEGORY_RU = dict(CATEGORIES)
# Ячейки, которые не надеваются (всё остальное с ячейкой - снаряжение: оружие, броня, кольца, костюмы...).
NOT_GEAR_SLOTS = {"", "MONEY", "QUEST_OBJECT", "CLAN_OBJECT", "BAG_OBJECT", "POTION_OBJECT", "JUNK_OBJECT",
                  "KEY_OBJECT", "POTION_ABILITY", "CURRENCY", "RECIPE", "ABILITY_BONUS", "PROFILE_GIFT"}
PROPHECY_RE = re.compile(r"пророчеств", re.I)
CHEST_RE = re.compile(r"сундук|ларец|шкатулк", re.I)
CRYSTAL_RE = re.compile(r"кристалл", re.I)
RECIPE_RE = re.compile(r"^рецепт", re.I)
POTION_RE = re.compile(r"зель|эликсир|настой|снадоб", re.I)


def category(name, rec):
    """Раздел предмета: resource / potion / prophecy / chest / crystal / recipe / other / gear."""
    flags = rec.get("flags") or {}
    slot = flags.get("slot") or ""
    if PROPHECY_RE.search(name):
        return "prophecy"
    if CHEST_RE.search(name) or flags.get("lottery"):
        return "chest"
    if CRYSTAL_RE.search(name):
        return "crystal"
    if slot == "RECIPE" or flags.get("recipe") or RECIPE_RE.search(name):
        return "recipe"
    if slot.startswith("POTION") or flags.get("potion") or POTION_RE.search(name):
        return "potion"
    if slot.startswith("RESOURCE_") or flags.get("craft"):
        return "resource"
    if flags:
        if slot in NOT_GEAR_SLOTS or slot.startswith("RESOURCE_") or flags.get("consumable"):
            return "other"
        return "gear"
    # из журнала, признаков игры нет: что бот продавал - почти всегда снаряжение со случайным названием
    return "gear" if rec.get("src") == "log-sold" else "other"
LOG_RE = re.compile(r"(Магазин|Банк): (продаём|кладём) «(.+)» x\d+")
LOG_FILES_MAX = 40              # из журналов берём последние столько дней (каждой вкладки)
SAVE_EVERY = 60.0               # без новых названий файл списка пишем не чаще


def clean_rules(raw):
    """Правила из settings.json: только известные значения и непустые названия."""
    if not isinstance(raw, dict):
        return {}
    return {str(k).strip(): v for k, v in raw.items() if str(k).strip() and v in RULES}


def rule_for(rules, item):
    return (rules or {}).get((item.get("name") or "").strip())


class Catalog:
    """Все предметы, которые бот видел. name -> {"icon", "flags", "n", "t", "src"}."""

    def __init__(self, base_dir):
        self.base_dir = base_dir
        self.path = os.path.join(base_dir, CATALOG_FILE)
        self.icon_dir = os.path.join(base_dir, ICON_DIR)
        self.lock = threading.Lock()
        self.items = {}
        self._saved = 0.0
        self._dirty = False
        self._icon_tries = {}      # номер картинки -> сколько раз игра ответила «ещё не загружена»
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                self.items = {k: v for k, v in data.items() if isinstance(v, dict)}
        except Exception:
            pass

    # ---- сбор ----
    def remember(self, bag_items):
        """Вещи из сумки (ответ моста "items")."""
        if not bag_items:
            return
        new = False
        now = int(time.time())
        with self.lock:
            for it in bag_items:
                name = (it.get("name") or "").strip()
                if not name or it.get("err"):
                    continue
                rec = self.items.get(name)
                if rec is None:
                    rec = self.items[name] = {"n": 0}
                    new = True
                rec["n"] = rec.get("n", 0) + 1
                rec["t"] = now
                rec["src"] = "bag"
                rec["flags"] = {k: it.get(k) for k in FLAG_KEYS if it.get(k) not in (None, False, "", 0)}
                if it.get("icon"):
                    rec["icon"] = str(it["icon"])
            self._dirty = True
        if new or time.monotonic() - self._saved > SAVE_EVERY:
            self.save()

    def remember_known(self, known_items):
        """Ответ моста "known": что игра уже знает (банк, зелья из групп перезарядки). Признаки из сумки (там игра
        говорит, можно ли продать/в банк) не затираем. Новых - сколько."""
        added = 0
        with self.lock:
            for it in known_items or []:
                name = (it.get("name") or "").strip()
                if not name or it.get("err"):
                    continue
                rec = self.items.get(name)
                if rec is None:
                    rec = self.items[name] = {"n": 0, "t": 0}
                    added += 1
                if rec.get("src") != "bag":
                    rec["src"] = "game-" + str(it.get("src") or "")
                    rec["flags"] = {k: it.get(k) for k in FLAG_KEYS if it.get(k) not in (None, False, "", 0)}
                if it.get("icon") and not rec.get("icon"):
                    rec["icon"] = str(it["icon"])
            if known_items:
                self._dirty = True
        if added:
            self.save()
        return added

    def seed_from_logs(self, log_dirs):
        """Названия из журналов бота: что продавал («Магазин: продаём «…»») и клал в банк. Новых - сколько."""
        added = 0
        files = []
        for d in log_dirs:
            files += sorted(glob.glob(os.path.join(d, "log_*.txt")))[-LOG_FILES_MAX:]
        found = {}
        for path in files:
            try:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    for line in f:
                        if "«" not in line:
                            continue
                        m = LOG_RE.search(line)
                        if m:
                            found[m.group(3).strip()] = "log-sold" if m.group(1) == "Магазин" else "log-bank"
            except OSError:
                continue
        with self.lock:
            for name, src in found.items():
                if name not in self.items:
                    self.items[name] = {"n": 0, "t": 0, "src": src}
                    added += 1
            if added:
                self._dirty = True
        if added:
            self.save()
        return added

    def save(self):
        with self.lock:
            if not self._dirty:
                return
            data = json.dumps(self.items, ensure_ascii=False)
            self._dirty = False
            self._saved = time.monotonic()
        try:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(data)
            os.replace(tmp, self.path)
        except OSError:
            pass

    def snapshot(self):
        with self.lock:
            return {k: dict(v) for k, v in self.items.items()}

    # ---- картинки ----
    def icon_path(self, icon):
        return os.path.join(self.icon_dir, f"{icon}.png") if icon else None

    def has_icon(self, icon):
        p = self.icon_path(icon)
        return bool(p) and os.path.isfile(p)

    def missing_icons(self, limit=20, names=None):
        """Номера картинок, которых ещё нет в item_icons (сначала - для names, потом недавно виденные)."""
        with self.lock:
            recs = [self.items[n] for n in (names or []) if n in self.items]
            recs += sorted(self.items.values(), key=lambda r: -(r.get("t") or 0))
        out = []
        for r in recs:
            icon = r.get("icon")
            if icon and icon not in out and self._icon_tries.get(icon, 0) < 5 and not self.has_icon(icon):
                out.append(icon)
                if len(out) >= limit:
                    break
        return out

    def store_icons(self, reply_icons):
        """Ответ моста "icons": {номер: base64 PNG | "" (грузится) | "!ошибка"}. Сколько сохранено."""
        saved = 0
        for icon, data in (reply_icons or {}).items():
            icon = str(icon)
            if not re.fullmatch(r"[\w.-]{1,40}", icon):
                continue
            if not data or str(data).startswith("!"):
                self._icon_tries[icon] = self._icon_tries.get(icon, 0) + (1 if not data else 5)
                continue
            try:
                raw = base64.b64decode(data)
                if not raw.startswith(b"\x89PNG"):
                    continue
                os.makedirs(self.icon_dir, exist_ok=True)
                with open(self.icon_path(icon), "wb") as f:
                    f.write(raw)
                saved += 1
            except (ValueError, OSError):
                continue
        return saved


def fetch_known(bridge, catalog, rounds=1, pause=3.0, alive=lambda: True):
    """Спросить у игры, какие предметы она уже знает (банк, зелья). Описания зелий игра в первый раз просит у
    сервера - поэтому второй заход через pause секунд. Новых - сколько; None - мост без команды "known"."""
    total = 0
    for k in range(rounds):
        if not alive() or bridge is None or not getattr(bridge, "running", False):
            break
        if k:
            time.sleep(pause)
        reply = bridge.command("known", timeout=4.0) or {}
        if not reply.get("ok"):
            return None if not k else total
        total += catalog.remember_known(reply.get("items"))
    return total


def fetch_icons(bridge, catalog, names=None, rounds=3, pause=1.0, alive=lambda: True):
    """Попросить у игры картинки, которых нет. Игра грузит их не сразу - спрашиваем несколько раз. Сколько новых."""
    total = 0
    for k in range(rounds):
        if not alive() or bridge is None or not getattr(bridge, "running", False):
            break
        ids = catalog.missing_icons(10, names)
        if not ids:
            break
        if k:
            time.sleep(pause)
        reply = bridge.command("icons", timeout=3.0, ids=ids) or {}
        if not reply.get("ok"):
            break   # старый мост без команды "icons" - картинок не будет до обновления клиента
        total += catalog.store_icons(reply.get("icons"))
    return total
