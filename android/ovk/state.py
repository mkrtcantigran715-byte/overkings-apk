"""Состояние мира из потока сервера: где я, сколько здоровья, кто вокруг, что в сумке, где нахожусь.

Только разбор уведомлений - никаких решений.

На карте мира своя позиция - только узел: `EnterRegionNotify.currentMapNode` при входе и `SetCurrentNodeNotify`
по прибытии (клиент по нему заканчивает ход: AdvMapHandler.onSetCurrentNodeNotify). x/y берутся из графа карты
(ovk/advmap.py). Ход: `MovementReply.movementTime` - сколько миллисекунд идти. Запас ходов - `UpdateTurnPointsNotify`.
`UpdateCharPositionNotify` - сообщение ПОЛЯ БОЯ (cmd.battlefield): точки x/y, а `t` в них - время, не номер узла.

Все методы терпят неполные сообщения: если сервер чего-то не прислал, поле просто не меняется.
"""
import time

from . import names

STAT_TEMP_SHARP_LEVEL = 1002707    # StatFirstName.CHARACTER_TEMPORARY_SHARPNESS_LEVEL
STAT_TEMP_SHARP_UNTIL = 1002709    # CHARACTER_TEMPORARY_SHARPENED_UNTIL
# CharEventType клиента (CharEventNotify.charEvent.type)
CHAR_EXP_GAINED, CHAR_LEVEL_GAINED = 101, 102
CHAR_BALANCE_CHANGE, CHAR_BANK_BALANCE, CHAR_TO_BANK, CHAR_PLATINUM = 401, 402, 403, 404
PLATINUM_K = 10000                 # PlatinumModel.PLATINUM_K: платина в окне = число / 10000


def node_id_enum(value):
    """"StatFirstName#1002707" / число -> число."""
    if isinstance(value, str) and "#" in value:
        value = value.rsplit("#", 1)[1]
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def node_id(node):
    """Номер узла из SerialPathNode (`t`) или из числа."""
    if isinstance(node, dict):
        node = node.get("t")
    try:
        return int(node)
    except (TypeError, ValueError):
        return None


class World:
    def __init__(self, my_id=None, graph_loader=None):
        self.my_id = int(my_id) if my_id is not None else None
        self.graph_loader = graph_loader   # map_id -> AdvMapGraph (обычно advmap.load); None - без координат
        self.graph = None
        self.graph_error = None     # почему граф не загрузился (для журнала)
        self.map_id = None
        self.map_node = None
        self.map_loads = 0          # сколько раз сервер прислал карту (EnterRegionNotify с map)
        self.region = None
        self.danger = False
        self.pos = (None, None)    # x/y на карте мира (по узлу и графу)
        self.bf_pos = (None, None)  # x/y на поле боя
        self.turn_points = None    # (сколько, максимум)
        self.moving = False
        self.move_target = None    # узел, куда идём (ставит тот, кто послал MovementCommand)
        self.move_started = None
        self.move_eta = None       # time.time() ожидаемого прибытия
        self.move_ms = None
        self.hp = (None, None)
        self.dead = False
        self.units = {}      # id -> {"name", "level", "pos", "hp", "kind"}
        self.items = {}      # prototypeId -> сколько пришло в последнем diff
        self.item_ids = {}   # prototypeId -> itemId экземпляра в сумке
        # Усиление персонажа тёмными кристаллами (AchievementModel.updateSharpnessLevels клиента): статы персонажа
        # CHARACTER_TEMPORARY_SHARPNESS_LEVEL / _SHARPENED_UNTIL (значение x1000). None - ещё не знаем.
        self.sharp_level = None
        self.sharp_until = None    # мс эпохи
        self.last_seen = 0.0
        # «Персонаж в цифрах» (окно): как Model.main.currentCharacter клиента. Уровень и опыт - из LoginReply
        # (CharacterLiteDto), золото и платина - EnterWorldReply.balance, дальше - CharEventNotify
        # (AddCharEventMessage клиента). Деньги - в меди, платина - x PLATINUM_K. None - ещё не знаем.
        self.char = {"name": None, "level": None, "exp": None, "prev_exp": None, "next_exp": None,
                     "money": None, "platinum": None, "bank": None, "premium_until": None, "max_hp": None}
        self.level_ups = 0
        self.exp_gained = 0
        self.money_gained = 0

    # ---- персонаж в цифрах ----
    def _set_lite(self, ch):
        if not isinstance(ch, dict):
            return
        for key, src in (("name", "name"), ("level", "level"), ("exp", "expirience"),
                         ("prev_exp", "prevLevelExpirience"), ("next_exp", "nextLevelExpirience")):
            if ch.get(src) is not None:
                self.char[key] = ch[src]

    def _on_EnterWorldReply(self, msg):
        bal = msg.get("balance") or {}
        if isinstance(bal, dict):
            if bal.get("money") is not None:
                self.char["money"] = int(bal["money"])
            if bal.get("platinum") is not None:
                self.char["platinum"] = int(bal["platinum"])
        left = msg.get("premiumAccountTimeLeft")
        if left is not None:
            self.char["premium_until"] = time.time() + float(left) / 1000.0 if float(left) > 0 else 0.0
        return []

    def _on_GetBankStateReply(self, msg):
        st = msg.get("state") or {}
        if isinstance(st, dict) and st.get("balance") is not None:
            self.char["bank"] = int(st["balance"])
        return []

    def _on_CharEventNotify(self, msg):
        ev = msg.get("charEvent") or {}
        if not isinstance(ev, dict):
            return []
        kind = node_id_enum(ev.get("type"))
        c = self.char
        delta = ev.get("balanceDelta")
        if kind == CHAR_EXP_GAINED and ev.get("expDelta") is not None:
            self.exp_gained += int(ev["expDelta"])
            if c["exp"] is not None:
                c["exp"] += int(ev["expDelta"])
        elif kind == CHAR_LEVEL_GAINED and ev.get("level") is not None:
            old = c["level"]
            c["level"] = int(ev["level"])
            for key, src in (("prev_exp", "prevLevelExpirience"), ("next_exp", "nextLevelExpirience")):
                if ev.get(src) is not None:
                    c[key] = ev[src]
            self.level_ups += 1
            return [f"НОВЫЙ УРОВЕНЬ: {c['level']}" + (f" (был {old})" if old is not None else "")]
        elif kind == CHAR_BALANCE_CHANGE and delta is not None:
            self.money_gained += int(delta)
            if c["money"] is not None:
                c["money"] += int(delta)
            if ev.get("balance") is not None:      # клиент: validateMyBalance - сервер прав
                c["money"] = int(ev["balance"])
        elif kind == CHAR_TO_BANK and delta is not None:
            if c["money"] is not None:
                c["money"] -= int(delta)
            if ev.get("balance") is not None:
                c["money"] = int(ev["balance"])
            if c["bank"] is not None:
                c["bank"] += int(delta)
        elif kind == CHAR_BANK_BALANCE and delta is not None and c["bank"] is not None:
            c["bank"] += int(delta)
        elif kind == CHAR_PLATINUM and delta is not None and c["platinum"] is not None:
            c["platinum"] += int(delta)
        return []

    def char_snapshot(self):
        """Для status.json: что знаем о персонаже (здоровье - последнее известное из боя)."""
        out = dict(self.char)
        hp, top = self.hp
        if top:
            out["max_hp"] = top
        out.update(hp=hp, dead=self.dead, level_ups=self.level_ups, exp_gained=self.exp_gained,
                   money_gained=self.money_gained, sharp=self.sharp_level)
        return out

    def set_char_stats(self, stats_dto):
        """CharacterStatsDto{baseStats, stats: StatOpContainer} - из LoginReply.loginInfo.characters[] или
        StatsChangeNotify. Нет стата временного усиления - уровень 0 (как клиент)."""
        container = (stats_dto or {}).get("stats") if isinstance(stats_dto, dict) else None
        if not isinstance(container, dict):
            return
        vals = {}
        for st in container.get("stats") or []:
            key = (st or {}).get("key") or {}
            first, sub = node_id_enum(key.get("statFirstName")), node_id_enum(key.get("statSubName"))
            if sub in (0, None):
                vals[first] = st.get("value")
        try:
            if STAT_TEMP_SHARP_LEVEL in vals:
                self.sharp_level = int(round(float(vals[STAT_TEMP_SHARP_LEVEL]) * 0.001))
                until = vals.get(STAT_TEMP_SHARP_UNTIL)
                self.sharp_until = float(until) * 0.001 if until is not None else None
            else:
                self.sharp_level, self.sharp_until = 0, 0.0
        except (TypeError, ValueError):
            pass

    def set_char_from_login(self, login_reply, char_id):
        info = (login_reply or {}).get("loginInfo") or {}
        for item in (info.get("characters") or []) if isinstance(info, dict) else []:
            char = item.get("character") if isinstance(item, dict) else None
            if isinstance(char, dict) and str(char.get("id")) == str(char_id):
                self.set_char_stats(item.get("stats"))
                self._set_lite(char)
                return

    def _on_StatsChangeNotify(self, msg):
        old = self.sharp_level
        self.set_char_stats(msg.get("stats"))
        if self.sharp_level != old and old is not None:
            return [f"усиление персонажа: {old} -> {self.sharp_level}"]
        return []

    # ---- разбор ----
    def feed(self, msg):
        """Обновить состояние и вернуть список событий для журнала."""
        if not isinstance(msg, dict):
            return []
        kind = msg.get("_t")
        handler = getattr(self, "_on_" + str(kind), None)
        if handler is None:
            return []
        try:
            events = handler(msg) or []
        except Exception as e:            # кривое сообщение не должно ломать наблюдение
            return [f"сбой разбора {kind}: {type(e).__name__}: {e}"]
        self.last_seen = time.time()
        return events

    def _set_node(self, node):
        self.map_node = node
        self.pos = (None, None)
        if node is not None and self.graph is not None and node in self.graph.nodes:
            self.pos = self.graph.nodes[node]

    def _on_EnterRegionNotify(self, msg):
        self.region = msg.get("regionName")
        self.danger = bool(msg.get("dangerousRegion"))
        amap = msg.get("map") or {}
        if isinstance(amap, dict) and amap.get("mapId") is not None:   # map приходит только при смене карты
            self.map_loads += 1          # клиент на это грузит карту и шлёт MapLoadedCommand (ovk/travel.py)
            self.map_id = amap.get("mapId")
            self.graph = None
            self.graph_error = None
            if self.graph_loader is not None:
                try:
                    self.graph = self.graph_loader(self.map_id)
                except Exception as e:     # нет сети/файла - живём без координат, причину пишем в журнал
                    self.graph = None
                    self.graph_error = f"{type(e).__name__}: {e}"
        self._set_node(node_id(msg.get("currentMapNode")))
        self.units.clear()
        return [f"регион: {self.where()}, узел {self.map_node}" + (", ОПАСНЫЙ (PvP)" if self.danger else "")
                + ("" if self.graph else ", графа карты нет"
                   + (f" ({self.graph_error})" if self.graph_error else ""))]

    @property
    def region_name(self):
        return names.region(self.region)

    def where(self):
        """«Окрестности Бервиля (Бервиль, карта 1)»."""
        return names.where(self.map_id, self.region)

    def start_move(self, target):
        """Отметить, что MovementCommand к узлу target отправлен."""
        self.move_target, self.move_started, self.move_eta, self.move_ms = int(target), time.time(), None, None
        self.moving = True

    def _on_MovementReply(self, msg):
        ms = msg.get("movementTime")
        self.moving = True
        self.move_ms = int(ms) if ms is not None else None
        self.move_eta = time.time() + self.move_ms / 1000.0 if self.move_ms is not None else None
        return [f"ход принят сервером: в пути {self.move_ms} мс" + (f" до узла {self.move_target}"
                                                                    if self.move_target else "")]

    def _on_SetCurrentNodeNotify(self, msg):
        node = node_id(msg.get("currentMapNode"))
        was = self.map_node
        self._set_node(node)
        took = f" за {time.time() - self.move_started:.1f} с" if self.move_started else ""
        events = [f"пришёл на узел {node} (был {was}){took}"]
        if self.move_target is not None and node != self.move_target:
            events[0] += f", цель была {self.move_target}"
        self.moving, self.move_target, self.move_started, self.move_eta = False, None, None, None
        return events

    def _on_UpdateTurnPointsNotify(self, msg):
        old = self.turn_points
        self.turn_points = (msg.get("turnPoints"), msg.get("maxTurnPoints"))
        return [] if old else [f"запас ходов {self.turn_points[0]:.1f}/{self.turn_points[1]:.0f}"]

    def _on_UpdateCharPositionNotify(self, msg):
        """Поле боя: позиция точками x/y (t - время)."""
        nodes = msg.get("nodes") or []
        last = nodes[-1] if nodes else None
        x = last.get("x") if isinstance(last, dict) else None
        y = last.get("y") if isinstance(last, dict) else None
        who = msg.get("sourceId")
        if x is None or y is None:
            return []
        if self.my_id is not None and who == self.my_id:
            self.bf_pos = (x, y)
        else:
            self.units.setdefault(int(who) if who else 0, {})["pos"] = (x, y)
        return []

    def _on_HitPointsNotify(self, msg):
        who = msg.get("sourceId")
        cur, top = msg.get("currentPoints"), msg.get("maxPoints")
        if self.my_id is not None and who == self.my_id:
            self.hp = (cur, top)
            self.dead = cur == 0
            return [f"моё здоровье {cur}/{top}"] if cur == 0 else []
        unit = self.units.setdefault(int(who) if who else 0, {})
        unit["hp"] = (cur, top)
        return []

    def _on_AttackableCharactersChangesNotify(self, msg):
        events = []
        for item in msg.get("changed") or []:
            if not isinstance(item, dict):
                continue
            uid = item.get("charId")
            if uid is None:
                continue
            info = item.get("info") or {}
            self.units[int(uid)] = {"name": item.get("name"), "kind": "pvp", "ambush": bool(item.get("ambush")),
                                    "level": info.get("level") if isinstance(info, dict) else None}
            events.append(f"в радиусе: {item.get('name')} (id {uid})")
        for uid in msg.get("removed") or []:
            if self.units.pop(int(uid), None):
                events.append(f"ушёл: {uid}")
        return events

    def _on_ContainersDiffNotify(self, msg):
        diff = msg.get("diff") or {}
        added = 0
        for container in (diff.get("containers") or []) if isinstance(diff, dict) else []:
            for slot in (container.get("changedSlots") or []):
                proto = slot.get("prototypeId") if isinstance(slot, dict) else None
                if proto is not None:
                    self.items[proto] = self.items.get(proto, 0) + int(slot.get("count") or 1)
                    if slot.get("count") == 0:             # предмет израсходован
                        self.item_ids.pop(proto, None)
                    elif slot.get("itemId") is not None:   # экземпляр в сумке - для UseItem (камень телепорта)
                        self.item_ids[proto] = int(slot["itemId"])
                    added += 1
        return [f"сумка изменилась: +{added}"] if added else []

    def _on_CastAbilityNotify(self, msg):
        name = msg.get("abilityName") or msg.get("abilityId")
        return [f"каст: {name}"]

    # ---- сводка ----
    def summary(self):
        x, y = self.pos
        hp, top = self.hp
        parts = [f"регион {self.where()}", f"узел {self.map_node}", f"позиция ({x}, {y})"]
        if self.moving:
            left = f", осталось {max(0.0, self.move_eta - time.time()):.1f} с" if self.move_eta else ""
            parts.append(f"иду к {self.move_target}{left}")
        if self.turn_points:
            parts.append(f"ходы {self.turn_points[0]:.1f}/{self.turn_points[1]:.0f}")
        if self.bf_pos != (None, None):
            parts.append(f"на поле боя ({self.bf_pos[0]}, {self.bf_pos[1]})")
        if hp is not None:
            parts.append(f"здоровье {hp}/{top}")
        if self.dead:
            parts.append("ПЕРСОНАЖ МЁРТВ")
        if self.units:
            near = ", ".join(str(u.get("name") or uid) for uid, u in list(self.units.items())[:6])
            parts.append(f"рядом {len(self.units)}: {near}")
        if self.items:
            parts.append(f"предметов видов {len(self.items)}")
        return "; ".join(parts)
