"""Состояние бота для окна panel.py: probe_login пишет status.json, окно читает его раз в секунду.

Мягкая остановка: окно создаёт stop.flag - бот заканчивает данж (если он внутри) и выходит сам.
Пароль, токены и почта сюда не пишутся.
"""
import json
import os
import re
import time

from . import names, slots

import app_paths as _app_paths
HERE = _app_paths.base_dir()   # рядом с exe (Nuitka onefile) или с исходником - одна и та же папка
STATUS_FILE = slots.path("status.json")   # у каждого аккаунта (слота) свои - см. ovk/slots.py
STOP_FILE = slots.path("stop.flag")

MIN_GAP = 1.0        # с: чаще писать незачем - окно читает status.json 2 раза в секунду
HEARTBEAT = 3.0      # с: даже без изменений отмечаемся - окно считает бота живым по полю updated (ждёт 15 с,
                     # а «картинка боя» - 5 с)

_data = {}
_written = 0.0
_body = ""           # состояние без поля updated - чтобы не переписывать файл без изменений


def mask_login(login):
    login = str(login or "")
    name, at, domain = login.partition("@")
    return (name[:3] + "***" + at + domain) if at else (login[:3] + "***" if login else "")


_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def mask_text(text):
    return _EMAIL.sub(lambda m: mask_login(m.group(0)), str(text))


def reset(**fields):
    """Новый прогон: прошлое состояние забываем."""
    _data.clear()
    _data.update({"pid": os.getpid(), "started": time.time(), "phase": "запуск", "running": True})
    update(force=True, **fields)


def update(force=False, **fields):
    """Обновить поля и записать не чаще раза в секунду (force - сразу).

    Файл переписывается, только если состояние изменилось: 5 ботов больше не меняют файл 10 раз в секунду
    (окно в это время его читает). Совсем без изменений - короткая отметка раз в HEARTBEAT секунд, чтобы
    окно не считало бота пропавшим (оно смотрит на поле updated)."""
    global _written, _body
    _data.update(fields)
    now = time.time()
    if not force and now - _written < MIN_GAP:
        return
    body = json.dumps({k: v for k, v in _data.items() if k != "updated"},
                      ensure_ascii=False, default=str, sort_keys=True)
    if not force and body == _body and now - _written < HEARTBEAT:
        return
    _written = now
    _body = body
    _data["updated"] = now
    tmp = f"{STATUS_FILE}.{os.getpid()}.tmp"   # свой временный файл на процесс
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(_data, f, ensure_ascii=False, default=str)
        os.replace(tmp, STATUS_FILE)
    except OSError:
        pass   # окно - не повод падать боту


def phase(text, **fields):
    update(force=True, phase=text, **fields)


VIEW_FILE = slots.path("view.flag")   # окно «Картинка боя» открыто - бот кладёт в status.json поле боя


def view_requested():
    return os.path.exists(VIEW_FILE)


def field_snapshot(b):
    """Поле боя для картинки: я, юниты (враги/союзники/помощник), камни. Только пока открыта картинка."""
    me = b.me.pos()
    units = []
    for u in b.units.values():
        p = u.pos()
        units.append({"id": u.id, "x": round(p[0]), "y": round(p[1]), "rel": u.rel, "alive": u.alive,
                      "name": u.name, "hp": u.hp, "mhp": u.mhp, "target": u.id == b.target,
                      "vis": getattr(u, "vis", None)})
    stones = []
    for o in b.obstacles.values():
        role = o.get("role")
        role = int(str(role).rsplit("#", 1)[-1]) if role is not None and str(role).rsplit("#", 1)[-1].isdigit() else None
        if role in (1, 2, 3, 4, 5):
            stones.append({"id": int(o["id"]), "x": o.get("x"), "y": o.get("y"), "role": role,
                           "used": int(o["id"]) in b.used_stones})
    return {"me": {"x": round(me[0]), "y": round(me[1]), "hp": b.me.hp, "mhp": b.me.mhp,
                   "vis": getattr(b.me, "vis", None), "casting": time.monotonic() - getattr(b, "last_cast", -99) < 1.0,
                   "name": getattr(b, "char_name", None)},
            "units": units, "stones": stones, "state": b.state, "war": b.war,
            "touch": b.touch[0] if b.touch else None, "bg": list(getattr(b, "background", None) or []),
            "skills": skills_snapshot(b), "pve_finished": b.pve_finished, "rooms": b.rooms, "kills": b.kills}


def skills_snapshot(b, now=None):
    """Панель умений картинки боя: [[stat, сколько с до готовности, откат с, что с ним, с назад нажато]].
    Что с ним: ready - можно жать, cd - откат, bench - отложено (сервер не начал), sent - нажато, ждём ответа,
    off - выключено в окне или сервером, base - базовый удар. Базовый - первым, дальше по номеру."""
    now = time.monotonic() if now is None else now
    out = []
    allowed = getattr(b, "allowed", None)
    stats = sorted((s for s in (getattr(b, "abilities", None) or {}) if s is not None),
                   key=lambda s: (s != getattr(b, "base", None), s))
    for stat in stats:
        info = b.abilities.get(stat) or {}
        if info.get("for") == 5:                    # FOR_ALLY_ONLY - только на другого союзника, бот не жмёт
            continue
        ready = max(0.0, (b.ready_at.get(stat) or 0) - now)
        bench = (b.bench.get(stat) or 0) - now
        cd = info.get("cooldown")
        if stat == getattr(b, "base", None):
            state = "base"
        elif not info.get("enabled", True) or (allowed is not None and stat not in allowed):
            state = "off"
        elif stat in b.cast_sent:
            state = "sent"
        elif bench > 0:
            state, ready = "bench", max(ready, bench if bench != float("inf") else 0.0)
        elif ready > 0:
            state = "cd"
        else:
            state = "ready"
        ago = now - b.cast_at[stat] if stat in getattr(b, "cast_at", {}) else None
        out.append([stat, round(ready, 1), round(float(cd) / 1000.0, 1) if cd else None, state,
                    round(ago, 1) if ago is not None else None])
    return out[:16]


def stop_requested():
    return os.path.exists(STOP_FILE)


def clear_stop():
    try:
        os.remove(STOP_FILE)
    except OSError:
        pass


def world_snapshot(w):
    """Сводка ovk.state.World для окна."""
    tp = w.turn_points
    return {"map": w.map_id, "region": w.region_name, "region_key": w.region, "map_name": names.map_name(w.map_id),
            "node": w.map_node, "danger": w.danger,
            "turns": [round(tp[0] or 0, 1), tp[1]] if tp else None,
            "moving_to": w.move_target if w.moving else None,
            "eta": round(max(0.0, w.move_eta - time.time()), 1) if w.moving and w.move_eta else None,
            "move_s": round(w.move_ms / 1000.0, 1) if w.moving and getattr(w, "move_ms", None) else None,
            "nearby": len(w.units), "items": len(w.items)}


def battle_snapshot(b, enemies=8):
    """Сводка ovk.battle.Battle для окна."""
    me = b.me.pos()
    foes = []
    for u in b.units.values():
        if u.rel == 2 or not u.alive:   # ALLY
            continue
        p = u.pos()
        foes.append({"name": u.name, "hp": u.hp, "mhp": u.mhp, "dist": round(abs(p[0] - me[0])),
                     "target": u.id == b.target})
    foes.sort(key=lambda f: f["dist"])
    return {"state": b.state, "hp": b.me.hp, "mhp": b.me.mhp, "x": round(me[0]), "y": round(me[1]),
            "war": b.war, "pve_finished": b.pve_finished, "rooms": b.rooms, "kills": b.kills,
            "seconds": round(time.monotonic() - b.started), "error": b.error,
            "enemies_total": len(foes), "enemies": foes[:enemies], "sigil_used": getattr(b, "sigil_used", 0),
            "casts": [[_ability(k), v] for k, v in sorted(b.casts.items(), key=lambda kv: -kv[1])[:6]]}


def _ability(stat):
    try:
        from .battle import ability_name
        return ability_name(stat)
    except Exception:
        return str(stat)
