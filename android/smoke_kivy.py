"""Проверка окна Kivy на ПК (нужен Python 3.11 + kivy): собрать окно, пройти все 7 разделов,
переключить аккаунты и виды «Журнал/Добыча/Сумка» на поддельных файлах бота. Телефон и сборка APK не нужны.

Запуск:  python android/smoke_kivy.py
"""
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = tempfile.mkdtemp(prefix="ovk-smoke-")
os.environ["ANDROID_PRIVATE"] = BASE          # папка бота - временная, исходники не трогаем
os.environ.setdefault("KIVY_NO_ARGS", "1")
sys.path.insert(0, HERE)


def write(path, data):
    os.makedirs(os.path.dirname(path) or BASE, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


def seed():
    write(os.path.join(BASE, "panel_settings.json"), {
        "login": "mkr.one@mail.ru", "char": "Деркалион", "point": "bosses", "travel": "stone",
        "skip": ["epic"], "regions": [10, 11, 12], "sigil": True, "difficulty": "NORMAL",
        "post": ["vip", "crystals", "sell", "bank"], "farm_view": "Журнал",
    })
    write(os.path.join(BASE, "status.json"), {
        "running": True, "updated": time.time(), "phase": "бой", "started": time.time() - 3700,
        "mode": "данж bosses · регионы 10,11,12", "char": "Деркалион", "runs": 7, "reconnects": 1,
        "account": "mkr***@mail.ru", "stopping": False, "wait_until": None,
        "world": {"map": 12, "region": "Даркар", "map_name": "Альмерик", "node": 31535,
                  "danger": True, "turns": [30.0, 30.0], "nearby": 0, "items": 48},
        "region_progress": {"map": 12, "done": 3, "total": 45},
        "hero": {"name": "Деркалион", "level": 50, "money": 2871572, "hp": 291776, "max_hp": 371437,
                 "dead": False, "level_ups": 0, "exp_gained": 12000, "premium_until": 0},
        "bag": {"free": 15, "capacity": 108, "bags": 6, "items": [
            [32018, "Осколки алмаза", 341, 11647, 4, False],
            [31486, "Орихалковый слиток", 73, 11650, 3, False]]},
        "loot": {"money": 3817, "kinds": 2, "items": [[1, "Осколки алмаза", 341, 11647, 4],
                                                      [2, "Орихалковый слиток", 73, 11650, 3]]},
        "battle": {"state": "fight", "hp": 291776, "mhp": 371437, "rooms": 2, "kills": 48,
                   "sigil_used": 1, "enemies": [{"name": "Скелет", "hp": 1056, "mhp": 2000, "dist": 3}],
                   "casts": [["Огненный шар", 12], ["Щит", 3]]},
        "last_log": "[17:20:00] [мир] состояние: регион Даркар (Альмерик, карта 12); узел 31535; бой",
        "captcha": None,
    })
    write(os.path.join(BASE, "stats.json"), {
        "running": False, "updated": time.time(), "days": {}, "session": {"passed": 7, "run_seconds": 3600},
        "current": None})
    with open(os.path.join(BASE, "probe_log.txt"), "w", encoding="utf-8") as f:
        for i in range(40):
            f.write(f"[12:00:{i:02d}] [мир] строка журнала {i}\n")
    # второй аккаунт - чтобы проверить кнопки «Акк 1..5»
    write(os.path.join(BASE, "slots", "2", "panel_settings.json"), {"login": "два@mail.ru", "char": "Тест"})
    write(os.path.join(BASE, "slots", "2", "status.json"),
          {"running": False, "updated": time.time(), "phase": "остановлен"})


def main():
    seed()
    import main as ui
    app = ui.OverkingsApp()
    root = app.build()
    app.root = root
    app.tick(0.5)
    for slot in (1, 2, 3):
        app.switch_slot(slot)
        for tab in ui.appcore.TABS:
            app.show_tab(tab)
            app.tick(0.5)
            app.tick(0.5)
        if slot == 1:
            for view in ui.appcore.VIEWS:
                app.show_tab("Фарм")
                app.set_view(view)
                app.tick(0.5)
            app.open_captcha(1)         # картинки нет - должен просто сказать, что её уже нет
    app.switch_slot(1)
    app.show_tab("Аккаунт")
    app.login_input.text = "mkr.one@mail.ru"
    app.pass_input.text = "пароль"
    app.save_account()
    app.tick(0.5)
    app.show_tab("Сводка")
    app.tick(0.5)
    print("\nsmoke_kivy: окно собралось, все разделы, аккаунты и виды прошли без ошибок")
    print("папка бота:", BASE)


if __name__ == "__main__":
    main()
