"""Предметы: описания прототипов (ResolveItemPrototypeCommand -> ResolveItemPrototypeReply) и поиск сигила.

Сигил (запись клиента 23.11): прототип со slotType POTION_ABILITY (100007), ITEM_POTION_TYPE_ID (1002401) = 6
(ABILITY) и статом BOTTLE_SUMMON_HENCHMAN (20091040) - призывает помощника, который сам подбирает добычу.
На поле боя клиент применяет его как UseItemCmd -> ConsumeAbilityRequest{itemPrototypeId, forceSelf}.
Известные: 31466 «Сигил шамана», 31463 «Сигил семаргла», 31479 «Сигил жертвы».
"""
SLOT_POTION_ABILITY = 100007
STAT_POTION_TYPE = 1002401
POTION_ABILITY = 6
STAT_SUMMON_HENCHMAN = 20091040


def _id(value):
    if isinstance(value, str) and "#" in value:
        value = value.rsplit("#", 1)[1]
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def stats(proto):
    """{statFirstName id: value} для statSubName#0."""
    out = {}
    container = proto.get("statOp") or {}
    for st in (container.get("stats") or []) if isinstance(container, dict) else []:
        key = st.get("key") or {}
        if _id(key.get("statSubName")) == 0:
            out[_id(key.get("statFirstName"))] = st.get("value")
    return out


def is_sigil(proto):
    if not isinstance(proto, dict):
        return False
    # призыв (BOTTLE_SUMMON_HENCHMAN) есть и у «Зачарованный Броллохан/Тифон/...» (живой прогон 23.11 22:46) -
    # сигил отличаем по имени
    if "сигил" not in str(proto.get("name") or "").lower():
        return False
    st = stats(proto)
    return STAT_SUMMON_HENCHMAN in st or (_id(proto.get("slotType")) == SLOT_POTION_ABILITY
                                          and st.get(STAT_POTION_TYPE) == POTION_ABILITY)


# Камни/свитки телепорта (Item.as isTeleportToSomewhere / ...Runic, StatFirstName): «куда угодно» - на выбранную
# карту и точку; рунический камень многоразовый (TeleportCharacterCommand.useRunicStone = true).
STAT_SCROLL_FREE_MOVEMENT = 5000002
STAT_RUNIC_FREE_MOVEMENT = 5000004


def teleport_kind(proto):
    """"runic" - рунический камень, "scroll" - свиток, None - не телепорт «куда угодно»."""
    if not isinstance(proto, dict):
        return None
    st = stats(proto)
    if st.get(STAT_RUNIC_FREE_MOVEMENT):
        return "runic"
    if st.get(STAT_SCROLL_FREE_MOVEMENT):
        return "scroll"
    return None


def pick_teleport(protos, item_ids):
    """(itemId, runic?, имя) камня телепорта из сумки: рунический (многоразовый) впереди свитка; None - нет."""
    best = None
    for p in protos or []:
        kind = teleport_kind(p)
        item_id = item_ids.get(int(p.get("prototypeId") or 0)) if kind else None
        if item_id is None:
            continue
        rank = 1 if kind == "runic" else 0
        if best is None or rank > best[0]:
            best = (rank, item_id, kind == "runic", str(p.get("name") or p.get("prototypeId")))
    return best[1:] if best else None


def pick_sigil(protos, prefer=None):
    """(prototypeId, имя) лучшего сигила: по имени prefer (часть имени), иначе самой высокой редкости."""
    sigils = [p for p in protos if is_sigil(p)]
    if not sigils:
        return None
    if prefer:
        want = str(prefer).strip().casefold()
        named = [p for p in sigils if want in str(p.get("name") or "").casefold()]
        if named:
            sigils = named
    best = max(sigils, key=lambda p: (_id(p.get("rarity")) or 0, -int(p.get("prototypeId") or 0)))
    return int(best["prototypeId"]), str(best.get("name") or best["prototypeId"])
