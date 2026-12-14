"""Статистика фарма - как блок СТАТИСТИКА старого бота: счётчики за сегодня (stats.json, по дням) и за запуск.

Пишет бот (probe_login), читает окно panel.py. В файле: days {дата: счётчики}, session (этот запуск),
current [регион, данж, time.time() начала] - что проходится сейчас, running, updated.
"""
import datetime
import json
import os
import time

from . import slots

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
STATS_FILE = slots.path("stats.json")   # у каждого аккаунта (слота) своя
KEEP_DAYS = 60          # сколько дней хранить
SAVE_INTERVAL = 30      # время работы сохраняется не реже, чем раз в столько секунд

COUNTERS = ("passed", "failed", "skipped", "deaths", "restarts", "laps", "loc_seconds", "timed_locs",
            "run_seconds", "kills", "rooms", "sigils", "services", "sold", "gold_sold", "deposited", "vip_chests",
            "crystals", "bank_visits")
BANK_LEFT = "[сумка] вышел из банка"   # строка журнала на каждый заход в банк (ovk/postfarm._leave)

REGION_NAMES = {3: "Конхобар", 4: "Метанойя", 5: "Панфобион", 10: "Сориан", 11: "Ортре", 12: "Альмерик",
                13: "Вергеланд", 14: "Харангерфьорд", 15: "Хеймскрингла"}


def _empty():
    return {name: 0 for name in COUNTERS}


def _today():
    return datetime.date.today().isoformat()


def region_name(map_id):
    try:
        return REGION_NAMES.get(int(map_id), f"карта {map_id}")
    except (TypeError, ValueError):
        return "?"


def _load_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def bank_visits_in_log(path):
    """Сколько раз бот выходил из банка по журналу (журнал уходит в архив в полночь - это «сегодня»)."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return sum(1 for line in f if BANK_LEFT in line)
    except OSError:
        return 0


class FarmStats:
    def __init__(self, path=STATS_FILE):
        self.path = path
        days = _load_file(path).get("days") or {}
        today = days.get(_today())
        self.days = {d: {**_empty(), **v} for d, v in days.items() if isinstance(v, dict)}
        if isinstance(today, dict) and "bank_visits" not in today:
            # счётчик появился 25.11 днём - походы в банк до этого за сегодня берём из журнала (он с полуночи)
            self.days[_today()]["bank_visits"] = bank_visits_in_log(os.path.join(os.path.dirname(path),
                                                                                 "probe_log.txt"))
        self.session = _empty()
        self.session_begun = False
        self.last_tick = None       # monotonic, пока бот в мире
        self.last_save = 0.0
        self.current = None         # [регион, данж, time.time() начала]

    def save(self):
        for day in sorted(self.days)[:-KEEP_DAYS]:
            del self.days[day]
        data = {"days": self.days, "session": self.session, "current": self.current,
                "running": self.last_tick is not None, "updated": time.time()}
        try:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
            os.replace(tmp, self.path)
        except OSError:
            pass
        self.last_save = time.monotonic()

    def _add(self, name, value=1):
        self.days.setdefault(_today(), _empty())[name] += value
        self.session[name] += value

    def _event(self, name, value=1):
        self._add(name, value)
        self.save()

    # ---- события бота ----
    def started(self):
        """Вход в мир. Сессия (этот запуск) обнуляется один раз на процесс - переподключение её не сбрасывает."""
        if not self.session_begun:
            self.session_begun = True
            self.session = _empty()
        self.last_tick = time.monotonic()
        self.save()

    def stopped(self):
        self.tick()
        self.last_tick = None
        self.current = None
        self.save()

    def location_started(self, map_id, name):
        self.current = [region_name(map_id), str(name or "?"), time.time()]
        self.save()

    def location_passed(self):
        """Данж пройден; время - от location_started."""
        current, self.current = self.current, None
        if current:
            self._add("loc_seconds", max(0.0, time.time() - current[2]))
            self._add("timed_locs")
        self._event("passed")

    def location_failed(self):
        self.current = None
        self._event("failed")

    def region_skipped(self):
        self._event("skipped")

    def death(self):
        self._event("deaths")

    def restart(self):
        self._event("restarts")

    def lap(self):
        self._event("laps")

    def battle(self, kills=0, rooms=0, sigils=0):
        for name, value in (("kills", kills), ("rooms", rooms), ("sigils", sigils)):
            if isinstance(value, int) and value > 0:
                self._add(name, value)
        self.save()

    # ---- постфарм (ovk/postfarm.py) ----
    def service_done(self):
        self._event("services")

    def sold_item(self, count=1, money=0):
        self._add("sold", count)
        if money and money > 0:
            self._add("gold_sold", money)
        self.save()

    def deposited_item(self, count=1):
        self._event("deposited", count)

    def bank_visit(self):
        self._event("bank_visits")

    def vip_opened(self, count=1):
        self._event("vip_chests", count)

    def crystals_used(self, count=1):
        self._event("crystals", count)

    def tick(self):
        """Из цикла бота: копит время работы (переход через полночь - в новый день)."""
        if self.last_tick is None:
            return
        now = time.monotonic()
        elapsed, self.last_tick = now - self.last_tick, now
        self._add("run_seconds", elapsed)
        if now - self.last_save >= SAVE_INTERVAL:
            self.save()


# ---- для окна ----
def snapshot(path=STATS_FILE):
    """(сегодня, этот запуск, current) из stats.json."""
    data = _load_file(path)
    day = {**_empty(), **((data.get("days") or {}).get(_today()) or {})}
    session = {**_empty(), **(data.get("session") or {})}
    current = data.get("current")
    fresh = data.get("running") and time.time() - (data.get("updated") or 0) < SAVE_INTERVAL * 3
    return day, session, current if fresh else None


def fmt_duration(seconds):
    seconds = int(seconds)
    h, m = seconds // 3600, seconds % 3600 // 60
    return f"{h} ч {m:02d} мин" if h else f"{m} мин"


def fmt_minutes(seconds):
    seconds = int(round(seconds))
    return f"{seconds // 60}:{seconds % 60:02d}"


def summary_lines(day, session, current):
    """Строки карточки: сегодня, неудачи, добыча, этот запуск. Строку боя (убито, комнат, сигил) убрали -
    лишняя (24.11); счётчики в stats.json остаются."""
    per_loc = fmt_minutes(day["loc_seconds"] / day["timed_locs"]) if day["timed_locs"] else "-"
    per_hour = f"{day['passed'] / (day['run_seconds'] / 3600):.1f}".replace(".", ",") \
        if day["run_seconds"] >= 600 else "-"
    line1 = (f"Сегодня: {day['passed']} лок.  ·  {per_loc} на лок.  ·  {per_hour} в час  ·  "
             f"работа {fmt_duration(day['run_seconds'])}")
    line2 = (f"Смертей {day['deaths']}  ·  не пройдено {day['failed']}  ·  пропущено {day['skipped']}  ·  "
             f"сбоев {day['restarts']}  ·  кругов {day['laps']}  ·  банк {day['services']}")
    now = ""
    if current:
        now = f"  ·  сейчас: {current[0]}, {current[1]} ({fmt_minutes(time.time() - current[2])})"
    line4 = f"Этот запуск: {session['passed']} лок. за {fmt_duration(session['run_seconds'])}{now}"
    return line1, line2, loot_line(day, "Добыча сегодня"), line4


def fmt_money(n, sign=False):
    """Деньги игры в меди (1 золото = 100 серебра = 10 000 меди): 12345 -> «1 з 23 с 45 м»."""
    n = int(round(n or 0))
    a = abs(n)
    g, s, c = a // 10000, a // 100 % 100, a % 100
    parts = ([f"{g:,} з".replace(",", " ")] if g else []) + ([f"{s} с"] if s else []) + ([f"{c} м"] if c or not a else [])
    return ("+" if sign and n > 0 else "−" if n < 0 else "") + " ".join(parts)


def loot_line(c, title):
    """«Добыча»: продано (выручка по цене продажи), в банк, VIP-сундуков, выручка в час."""
    parts = [f"продано {int(c.get('sold', 0))} (~{fmt_money(c.get('gold_sold', 0))})",
             f"в банк ходил {int(c.get('bank_visits', 0))} раз", f"VIP-сундуков {int(c.get('vip_chests', 0))}"]
    if c.get("crystals"):
        parts.append(f"тёмных кристаллов {int(c['crystals'])}")
    if c.get("run_seconds", 0) >= 600 and c.get("gold_sold"):
        parts.append(f"~{fmt_money(c['gold_sold'] / (c['run_seconds'] / 3600))} в час")
    return f"{title}: " + "  ·  ".join(parts)
