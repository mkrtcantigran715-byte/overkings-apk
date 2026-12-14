"""Вход в мир без клиента - как startup/EnterWorld.as.

Порядок в клиенте: LoginCommand -> LoginReply -> EnterWorldCommand -> EnterWorldReply (состояние персонажа,
регион, токен сервисных узлов) -> загрузка карты -> MapLoadedCommand -> CommandExecutedReply -> EnterRegionNotify.

Поля EnterWorldCommand (из EnterWorld.as): characterId = id персонажа, clientType = режим клиента (DESKTOP = 3),
clientVersion = версия SWF (1481), debugPlayer = отладчик, asCommonPlayer = не shift-клик (обычно true),
k1 = "" (для desktop), k2 = номер устройства.
"""
# Профиль входа (--profile=...):
#   "overbot" (основной) - как OverBot, запись 23.11 23:39: LoginCommand и EnterWorldCommand с k2 = "" (без номера
#       устройства), clientType DESKTOP = 3, asCommonPlayer = false, MapLoadedCommand не шлёт (EnterRegionNotify
#       приходит и без него), сразу после EnterWorldReply - AuthSession на сервисном узле.
#   "client" - как клиент ПК desktop-2.0.11, запись 23.11 22:17: k2 = номер устройства, WEB = 1 (StartUpCMD ставит
#       mode = WEB), asCommonPlayer = true, MapLoadedCommand после EnterWorldReply.
PROFILES = {
    "overbot": {"client_type": "ClientType#3", "as_common": False, "device": False, "map_loaded": False},
    "client": {"client_type": "ClientType#1", "as_common": True, "device": True, "map_loaded": True},
}
PROFILE = ["overbot"]


def profile():
    return PROFILES.get(PROFILE[0]) or PROFILES["overbot"]


def client_type():
    return profile()["client_type"]


CLIENT_VERSION = 1481            # версия SWF, она же в Referer/на сайте
MAP_LOADED = {"_t": "MapLoadedCommand"}
STOP = {"_t": "StopMovementCommand"}


def move_command(path):
    """Шаг по узлам: как JustMoveToServiceCMD - все узлы пути по соседним рёбрам БЕЗ стартового, последний -
    цель. Путь строит ovk/advmap.py (AdvMapGraph.path); один дальний узел сервер отклоняет (CommandFailedReply)."""
    return {"_t": "MovementCommand", "path": [int(node) for node in path]}


def enter_world_command(character_id, device_id, as_common_player=None):
    """Пакет входа в мир по текущему профилю. seqId проставит Connection.send."""
    if as_common_player is None:
        as_common_player = profile()["as_common"]
    return {"_t": "EnterWorldCommand",
            "asCommonPlayer": bool(as_common_player),
            "characterId": int(character_id),
            "clientType": client_type(),
            "clientVersion": CLIENT_VERSION,
            "debugPlayer": False,
            "k1": "", "k2": device_id,
            "trialParams": None}


def character_id(login_reply, name=None):
    """id персонажа из LoginReply (CharacterInfo.character.id): по имени (без учёта регистра), если задано,
    иначе первого. None - нет такого."""
    info = (login_reply or {}).get("loginInfo") or {}
    chars = info.get("characters") if isinstance(info, dict) else None
    if name:
        want = str(name).strip().casefold()
        for item in chars or []:
            char = item.get("character") if isinstance(item, dict) else None
            if isinstance(char, dict) and str(char.get("name") or "").casefold() == want:
                return char.get("id")
        return None
    for item in chars or []:
        char = item.get("character") if isinstance(item, dict) else None
        if isinstance(char, dict) and char.get("id") is not None:
            return char["id"]
        if isinstance(item, dict) and item.get("id") is not None:
            return item["id"]
        for key in ("characterId", "charId", "id"):
            value = item.get(key) if isinstance(item, dict) else None
            if value is not None:
                return value
    return None
