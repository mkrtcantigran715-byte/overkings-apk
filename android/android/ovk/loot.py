"""«Добыча за сессию» (вкладка «Фарм»): что прибавилось в сумке и банке с запуска бота и сколько монет пришло.

Откуда: ovk/inventory.Inventory (EnterWorldReply.inventoryState + ContainersDiffNotify + GetBankStateReply) - после
каждого изменения считаем, сколько штук каждого prototypeId лежит в сумках и сундуках банка; рост - добыча.
Монеты - рост World.char["money"] (CharEventNotify BALANCE_CHANGE). Имя и картинка - ResolveItemPrototypeReply
(name, iconId, rarity).

Не считается: пока идёт постфарм (продажа, банк, VIP-сундуки - вещи переезжают, монеты от продажи - это выручка, она
в «Добыча сегодня»), и после входа/переподключения - тогда только запоминаем, что лежит. Убыль (продали, потратили
сигил) не вычитается. Сессия - один запуск бота, переподключения её не обрывают (объект живёт в RUN).
"""
from .inventory import MONEY_PROTOTYPE, _id

MAX_ROWS = 200


class Loot:
    def __init__(self):
        self.gained = {}       # prototypeId -> штук
        self.money = 0         # медь
        self.last = None       # prototypeId -> сколько лежало при прошлом подсчёте; None - ещё не смотрели
        self.last_money = None
        self.order = {}        # prototypeId -> когда впервые выпал (порядок при равном счёте)
        self.info = {}         # prototypeId -> (имя, iconId, редкость)

    def rebase(self):
        """После входа в мир / переподключения: прошлое состояние не сравниваем."""
        self.last = None
        self.last_money = None

    @staticmethod
    def counts(inv):
        out = {}
        holders = [inv.bags()] + ([inv.bank_bags()] if inv.bank_known else [])
        for bags in holders:
            for cid, _ in bags:
                for it in inv.containers[cid]["slots"].values():
                    pid = int(it.get("prototypeId") or 0)
                    if pid and pid != MONEY_PROTOTYPE:
                        out[pid] = out.get(pid, 0) + int(it.get("count") or 1)
        return out

    def update(self, inv, counting=True):
        """После сообщения о сумке/банке. counting=False (постфарм) - только запомнить. Что прибавилось: {proto: n}."""
        now = self.counts(inv)
        if not now and not inv.bags():
            return {}          # сумка ещё не пришла
        new = {}
        if counting and self.last is not None:
            for pid, n in now.items():
                d = n - self.last.get(pid, 0)
                if d > 0:
                    new[pid] = d
                    self.order.setdefault(pid, len(self.order))
                    self.gained[pid] = self.gained.get(pid, 0) + d
        self.last = now
        return new

    def update_money(self, money, counting=True):
        if money is None:
            return 0
        d = 0
        if counting and self.last_money is not None and money > self.last_money:
            d = money - self.last_money
            self.money += d
        self.last_money = money
        return d

    def _learn(self, inv):
        # описания - в себе: после переподключения Inventory новый, а имена уже выпавшего нужны
        for pid in self.gained:
            p = inv.protos.get(pid)
            if p and pid not in self.info:
                icon = p.get("iconId")
                self.info[pid] = (str(p.get("name") or "").strip(), int(icon) if icon else None,
                                  _id(p.get("rarity")) or 0)

    def unknown(self, inv):
        """Выпавшее, у чего ещё нет описания (имя, картинка) - спросить ResolveItemPrototypeCommand."""
        self._learn(inv)
        return sorted(pid for pid in self.gained if pid not in self.info)

    def snapshot(self, inv):
        """Для status.json: {"money", "items": [[proto, имя, штук, iconId, редкость], ...]} - больше штук выше."""
        self._learn(inv)
        rows = []
        for pid, n in self.gained.items():
            name, icon, rarity = self.info.get(pid, ("", None, 0))
            rows.append([pid, name, n, icon, rarity])
        rows.sort(key=lambda r: (-r[2], self.order.get(r[0], 0)))
        return {"money": self.money, "items": rows[:MAX_ROWS], "kinds": len(rows)}
