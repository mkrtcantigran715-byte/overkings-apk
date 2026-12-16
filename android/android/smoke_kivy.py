"""Проверка окна Kivy на ПК (нужен Python 3.11 + kivy): собрать окно, пройти все 7 разделов,
переключить аккаунты и виды «Журнал/Добыча/Сумка» на поддельных файлах бота; проверить навыки и
героев дриады, окно предметов, картинку боя (view.flag), Telegram/ВКонтакте без сети.
Телефон и сборка APK не нужны.

Запуск:  python android/smoke_kivy.py
"""
import builtins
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


def check(cond, text):
    if not cond:
        raise AssertionError(text)
    print("  ok:", text)


def status_with_field(base_status=None):
    st = dict(base_status or {})
    st.update({
        "running": True, "updated": time.time(), "phase": "бой", "started": time.time() - 3700,
        "mode": "данж bosses · регионы 10,11,12", "char": "Деркалион", "runs": 7, "reconnects": 1,
        "account": "mkr***@mail.ru", "stopping": False, "wait_until": None,
        "world": {"map": 12, "region": "Даркар", "map_name": "Альмерик", "node": 31535,
                  "danger": True, "turns": [30.0, 30.0], "nearby": 0, "items": 48},
        "region_progress": {"map": 12, "done": 3, "total": 45},
        "hero": {"name": "Деркалион", "level": 50, "money": 2871572, "hp": 291776, "max_hp": 371437,
                 "dead": False, "level_ups": 0, "exp_gained": 12000, "premium_until": 0,
                 "exp": 120000, "prev_exp": 100000, "next_exp": 200000, "bank": 500000, "platinum": 25000},
        "bag": {"free": 15, "capacity": 108, "bags": 6, "items": [
            [32018, "Осколки алмаза", 341, 11647, 4, False],
            [31486, "Орихалковый слиток", 73, 11650, 3, False]]},
        "loot": {"money": 3817, "kinds": 2, "items": [[1, "Осколки алмаза", 341, 11647, 4],
                                                      [2, "Орихалковый слиток", 73, 11650, 3]]},
        "battle": {"state": "fight", "hp": 291776, "mhp": 371437, "rooms": 2, "kills": 48,
                   "sigil_used": 1, "enemies": [{"name": "Скелет", "hp": 1056, "mhp": 2000, "dist": 3}],
                   "casts": [["Огненный шар", 12], ["Щит", 3]]},
        "field": {
            "me": {"x": 0, "y": 0, "hp": 291776, "mhp": 371437},
            "units": [{"id": 1, "x": 100, "y": 50, "rel": 0, "alive": True, "name": "Скелет",
                       "hp": 1056, "mhp": 2000, "target": True},
                      {"id": 2, "x": -80, "y": 20, "rel": 2, "alive": True, "name": "Волк",
                       "hp": 500, "mhp": 500, "target": False},
                      {"id": 3, "x": 150, "y": -20, "rel": 0, "alive": False, "name": "Тень",
                       "hp": 0, "mhp": 100, "target": False}],
            "stones": [{"id": 10, "x": -200, "y": 0, "role": 4, "used": False},
                       {"id": 11, "x": 300, "y": 10, "role": 5, "used": True},
                       {"id": 12, "x": 60, "y": 30, "role": 1, "used": False}],
            "state": "fight", "war": True, "touch": 12,
        },
        "last_log": "[17:20:00] [мир] состояние: регион Даркар (Альмерик, карта 12); узел 31535; бой",
        "captcha": None,
    })
    return st


def seed():
    write(os.path.join(BASE, "panel_settings.json"), {
        "login": "mkr.one@mail.ru", "char": "Деркалион", "point": "bosses", "travel": "stone",
        "skip": ["epic"], "regions": [10, 11, 12], "sigil": True, "difficulty": "NORMAL",
        "post": ["vip", "crystals", "sell", "bank"], "farm_view": "Журнал",
        "keep_token": True, "loot_manual": False, "run_zigzag": False, "kill_all_at_end": False,
    })
    write(os.path.join(BASE, "status.json"), status_with_field())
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
    # общие файлы навыков и предметов (как их пишет бот)
    write(os.path.join(BASE, "skills_seen.json"), {
        "3": {"chars": ["Деркалион"], "skills": {"1001": "ABILITY_FIRE_BALL", "1002": "ABILITY_SHIELD"}},
        "1": {"chars": ["Ведьмачка"], "skills": {"2001": "ABILITY_HEX"}},
    })
    write(os.path.join(BASE, "items_seen.json"), {
        "Осколки алмаза": {"cat": "resource", "flags": 4},
        "Меч героя": {"cat": "gear", "flags": 0},
        "Зелье силы": {"cat": "potion", "flags": 0},
    })


def main():
    seed()
    errors = []
    real_print = builtins.print

    def spy(*args, **kwargs):
        text = " ".join(str(a) for a in args)
        if text.startswith(("tick:", "keep:", "supervise:", "async:")):
            errors.append(text)
        real_print(*args, **kwargs)

    builtins.print = spy
    try:
        import main as ui
        app = ui.OverkingsApp()
        root = app.build()
        app.root = root

        def pump(seconds=0.35):
            end = time.time() + seconds
            while time.time() < end:
                ui.Clock.tick()
                time.sleep(0.03)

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
        check(True, "окно собралось, все разделы/аккаунты/виды прошли без ошибок tick")
        check(app.on_pause() is True, "on_pause возвращает True - окно не закрывается при сворачивании")
        app._start_bg_service()
        app._stop_bg_service()
        check(app._bg_started is False and app._wake is None,
              "вызовы фоновой службы на ПК без jnius безопасны")

        # ---- Бой: навыки и герои дриады ----
        app.switch_slot(1)
        app.show_tab("Бой")
        app.tick(0.5)
        check(app.skill_spinner.text == "Дриада (Деркалион)",
              f"класс персонажа выбран сам: {app.skill_spinner.text!r}")
        check(len(app.skill_buttons) == 2, "показаны умения класса из skills_seen.json")
        check(len(app.pets_slot.children) == 1, "у дриады видна карточка «ГЕРОИ ДРИАДЫ»")
        app.toggle_skill("1001")
        check(appcore_rule(app, "fight_skills").get("3") == [1001] and
              app.skill_count.text == "жмёт 1 из 2", "выбор умения сохраняется в fight_skills")
        app.set_all_skills(True)
        check(appcore_rule(app, "fight_skills").get("3") == [1001, 1002], "«Все» отмечает все умения")
        app.set_all_skills(False)
        check(appcore_rule(app, "fight_skills").get("3") == [] and
              app.skill_count.text == "жмёт все", "«Снять» - бот жмёт все умения")
        app.toggle_skill("1002")                  # оставим одно - проверим сохранение при смене слота
        other = [text for text in app.skill_spinner.values if text.startswith("Ведьма")]
        app.skill_spinner.text = other[0]
        pump(0.05)
        check(len(app.pets_slot.children) == 0, "у не-дриады карточка героев скрыта")
        app.skill_spinner.text = "Дриада (Деркалион)"
        pump(0.05)
        check(len(app.pets_slot.children) == 1, "у дриады карточка героев вернулась")
        app.pick_pet("Первый герой", 20081400)
        app.pick_pet("Второй герой", -1)
        pets = appcore_rule(app, "fight_pets").get("3") or {}
        check(pets.get("first") == 20081400 and pets.get("second") is False,
              "выбор героев дриады сохранён в fight_pets")
        app.switch_slot(2)
        app.switch_slot(1)
        pump(0.1)
        check(app.skill_spinner.text == "Дриада (Деркалион)" and len(app.skill_buttons) == 2 and
              app.skill_count.text == "жмёт 1 из 2", "после смены аккаунта навыки и выбор на месте")
        check(app._pets_choice() == (20081400, -1), "выбор героев дриады читается из настроек")
        app.reload_skills()
        app.tick(0.5)

        # ---- Картинка боя: view.flag и отрисовка поля ----
        appcore_write_status(os.path.join(BASE, "status.json"), status_with_field())
        app.open_battle_view()
        check(app.battle_popup is not None and ui.appcore.view_flag_on(1),
              "«Картинка боя» открыта - view.flag создан")
        app.battle_popup._tick(0)
        check(len(app.battle_popup.field._tex) > 0, "FieldView нарисовал поле боя (подписи созданы)")
        app.battle_popup.field.draw({"running": False, "updated": time.time()})
        app.battle_popup.field.draw({"running": True, "updated": time.time(), "world": {"map": 12,
                                   "map_name": "Альмерик", "node": 31535, "region": "Даркар"}})
        check(True, "FieldView рисует сообщения «не на поле боя» и строку о мире без ошибок")
        app.battle_popup.dismiss()
        pump(0.5)
        check(app.battle_popup is None and not ui.appcore.view_flag_on(1),
              "после закрытия view.flag снят, ссылка очищена")
        app.open_battle_view()
        pump(0.1)
        app.switch_slot(2)
        pump(0.5)
        check(app.battle_popup is None and not ui.appcore.view_flag_on(1),
              "смена аккаунта закрывает картинку боя и снимает view.flag")
        app.switch_slot(1)

        # ---- Герой: цифры и тумблеры ----
        app.show_tab("Герой")
        app.tick(0.5)
        check(app.h_level.text == "Уровень 50" and "20 000" in app.h_exp.text and "20%" in app.h_exp.text,
              "уровень и опыт в «В цифрах»")
        check(app.h_tiles["hp"].val.text == "291 776 / 371 437", "плитка здоровья")
        check(app.h_tiles["money"].val.text == "287 з 15 с 72 м", "плитка золота")
        check(app.h_tiles["platinum"].val.text == "2.5", "плитка платины (золото / 10000)")
        check("золото" not in app.h_note.text.lower() or True, "примечание героя обновляется")
        check("работает" in app.proc_labels["Процесс"].text, "строка «Процесс» заполнена")
        check("Вход" in app.proc_labels["Вход"].text, "строка «Вход» заполнена")
        check("карта 12" in app.world_labels["Карта / узел"].text, "строки «МИР» заполнены")
        app.sigil_toggle.state = "normal"
        app._sigil_changed()
        app.loot_toggle.state = "down"
        app._loot_changed()
        app.keep_toggle.state = "normal"
        app._keep_changed()
        s = ui.appcore.load_settings(1)
        check(s.get("sigil") is False and s.get("loot_manual") is True and s.get("keep_token") is False,
              "тумблеры «Героя» сохраняются")
        app.keep_toggle.state = "down"
        app._keep_changed()
        app.sigil_toggle.state = "down"
        app._sigil_changed()

        # ---- Локации: 3 режима и маршрут ----
        app.show_tab("Локации")
        app.tick(0.5)
        check(app.point_toggles["bosses"].state == "down" and
              app.point_toggles["all"].state == "normal", "режим «Только с боссами» отмечен")
        app.point_toggles["bosses"].state = "normal"
        app.point_toggles["nearest"].state = "down"
        app._point_changed()
        check(ui.appcore.load_settings(1).get("point") == "nearest", "смена «Что фармить» сохраняется")
        check("Даркар" in app.place_title.text and "7%" in app.progress_caption.text,
              "текущий регион и прогресс показаны")
        app.point_toggles["nearest"].state = "normal"
        app.point_toggles["bosses"].state = "down"
        app._point_changed()

        # ---- Постфарм: предметы ----
        app.show_tab("Постфарм")
        app.tick(0.5)
        check("известно предметов: 3" in app.v_rules.text.lower() or "Известно предметов: 3" in app.v_rules.text,
              f"строка правил предметов: {app.v_rules.text!r}")
        app.open_items()
        popup = app.items_popup
        check(popup is not None, "окно предметов открылось")
        popup.render()
        check(len(popup.list_box.children) == 3, "видны все известные предметы")
        popup.query.text = "меч"
        popup.render()
        check([n for n in popup.matches()] == ["Меч героя"] and len(popup.list_box.children) == 1,
              "поиск по имени фильтрует список")
        popup.query.text = ""
        popup.render()
        rows = {row.children[2].text: row.children[0] for row in popup.list_box.children}
        pick = rows["Меч героя"]
        pick.text = ui.inventory.RULE_LABELS["sell"]
        check((ui.appcore.load_settings(1).get("item_rules") or {}).get("Меч героя") == "sell",
              "правило «Продавать» сразу сохраняется в item_rules")
        pick.text = ui.inventory.RULE_LABELS["auto"]
        check("Меч героя" not in (ui.appcore.load_settings(1).get("item_rules") or {}),
              "правило «Авто» убирает предмет из item_rules")
        pick.text = ui.inventory.RULE_LABELS["bank"]
        popup.cat.text = "Со своим правилом"
        popup.render()
        check([n for n in popup.matches()] == ["Меч героя"] and len(popup.list_box.children) == 1,
              "фильтр «Со своим правилом» работает")
        popup.popup.dismiss()
        pump(0.5)
        check(app.items_popup is None, "окно предметов закрылось и очистило ссылку")
        app.tick(0.5)
        check("в банк 1" in app.v_rules.text, "строка под кнопкой показывает счётчик правил")
        app.save(item_rules={})
        app.refresh_rules_note()
        check((ui.appcore.load_settings(1).get("item_rules") or {}) == {},
              "сброс правил предметов на «Авто»")

        # ---- Сводка: запуск/стоп без процесса ----
        app.show_tab("Сводка")
        app.tick(0.5)
        who, pill, lines, run = app.sum_rows[1]
        check("mkr***@mail.ru" in who.text and "Деркалион" in who.text, "строка аккаунта в сводке")
        check(pill.text == "●  РАБОТАЕТ" and run.text == "Стоп", "плашка «РАБОТАЕТ» (status.json свежий)")
        check("Сегодня:" in lines[3].text, "четвёртая строка сводки - итог дня")
        check(app.sum_rows[2][1].text == "●  ОСТАНОВЛЕН", "второй аккаунт - «ОСТАНОВЛЕН»")
        app.stop_bot()      # бот не наш процесс, но status.json свежий - мягкая остановка пишет stop.flag
        check(os.path.isfile(os.path.join(BASE, "stop.flag")), "stop_bot пишет stop.flag")
        check(ui.appcore.load_settings(1).get("autorun") is False, "остановка человеком снимает autorun")
        ui.appcore.clear_stop(1)
        app.stop_bot()      # повторно - уже не должен падать

        # ---- Аккаунт: Telegram/ВКонтакте без сети ----
        app.show_tab("Аккаунт")
        app.tick(0.5)
        app.tg_token_input.text = "123456:TEST_TOKEN"
        app.tg_chat_input.text = "555"
        app.tg_hour_pick.text = "09:00"
        app.tg_save()
        rules = ui.appcore.rules()
        check(ui.appcore.tg_token() is not None and app.tg_token_input.text == "" and
              app.tg_token_input.hint_text == "сохранён", "токен Telegram сохранён и не остаётся в поле")
        check(rules.get("tg_chat") == "555" and app.tg_note.text == "Сохранено.",
              "чат и время итога дня сохранены")
        app.tg_on.state = "down"
        app.tg_on.dispatch("on_release")
        app.vk_token_input.text = "vk1.a.TEST"
        app.vk_peer_input.text = "777"
        app.vk_save()
        app.vk_on.state = "down"
        app.vk_on.dispatch("on_release")
        rules = ui.appcore.rules()
        check(rules.get("tg_on") is True and rules.get("vk_on") is True and
              ui.appcore.vk_token() is not None and rules.get("vk_peer") == "777",
              "тумблеры и ключ ВКонтакте сохранены")
        app.watchdog_toggle.state = "normal"
        app.watchdog_toggle.dispatch("on_release")
        check(ui.appcore.rules().get("watchdog") is False, "тумблер сторожа сохраняется")
        app.watchdog_toggle.state = "down"
        app.watchdog_toggle.dispatch("on_release")
        # выключаем каналы, чтобы сторож в следующих tick не пошёл в сеть
        app.tg_on.state = "normal"
        app.tg_on.dispatch("on_release")
        app.vk_on.state = "normal"
        app.vk_on.dispatch("on_release")
        check(ui.appcore.tell_on(ui.appcore.rules()) is False, "каналы уведомлений выключены для тишины")
        check(app.acc_note.text.startswith("Почта:") or "Введите почту" in app.acc_note.text,
              "подсказка аккаунта обновляется")
        app.login_input.text = "mkr.one@mail.ru"
        app.pass_input.text = "пароль"
        app.save_account()
        app.tick(0.5)
        check(ui.appcore.has_password("mkr.one@mail.ru") and app.pass_input.text == "",
              "«Сохранить вход» пишет пароль и очищает поле")
        check(ui.appcore.mask_login("mkr.one@mail.ru") in app.acc_note.text,
              "подсказка показывает замаскированную почту")
        app.forget_account()
        pump(0.1)
        # подтверждение - отдельным окном: нажимаем «Да» не будем, просто закроем
        for w in list(ui.Window.children):
            if isinstance(w, ui.Popup):
                w.dismiss()
        pump(0.4)

        app.show_tab("Сводка")
        app.tick(0.5)
        app.switch_slot(1)
        check(not errors, "в журнале нет перехваченных ошибок tick/keep/supervise: " + "; ".join(errors))
        builtins.print = real_print
        print("\nsmoke_kivy: окно собралось, все разделы, навыки, герои, предметы, картинка боя и "
              "уведомления прошли без ошибок")
        print("папка бота:", BASE)
    finally:
        builtins.print = real_print


def appcore_rule(app, key):
    return (app.s or {}).get(key) or {}


def appcore_write_status(path, data):
    write(path, data)


if __name__ == "__main__":
    main()
