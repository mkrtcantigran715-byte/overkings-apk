"""Проверка ядра Android-окна обычным Python (без Kivy): настройки, аргументы бота, status.json, капча,
журнал, accounts.json. Запуск:  python android/check_appcore.py  (после sync_bot.py)

Здесь же проверяется синтаксис main.py/botproc.py (compile), чтобы ошибка нашлась до долгой сборки APK.
"""
import json
import os
import py_compile
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import appcore  # noqa: E402
import botproc  # noqa: E402


def check(cond, text):
    if not cond:
        raise AssertionError(text)
    print("  ok:", text)


def main():
    print("1) синтаксис файлов APK")
    for name in ("main.py", "botproc.py", "appcore.py", "service.py"):
        py_compile.compile(os.path.join(HERE, name), doraise=True,
                           cfile=os.path.join(tempfile.mkdtemp(), name + "c"))
    check(True, "main.py, botproc.py, appcore.py, service.py компилируются")
    spec = open(os.path.join(HERE, "buildozer.spec"), encoding="utf-8").read()
    check("services = keeper:service.py:foreground:foregroundServiceType=dataSync" in spec,
          "buildozer.spec: фоновая служба keeper объявлена (foreground, dataSync)")
    check("FOREGROUND_SERVICE_DATA_SYNC" in spec and "POST_NOTIFICATIONS" in spec and
          "WAKE_LOCK" in spec, "buildozer.spec: разрешения службы и wakelock")
    import service as service_mod
    check(service_mod.IDLE_STOP > 0 and callable(service_mod.main) and
          not hasattr(service_mod, "OverkingsApp"), "service.py без Kivy: запускается только как служба p4a")

    print("2) пути и настройки (временная папка вместо папки приложения)")
    tmp = tempfile.mkdtemp(prefix="ovk-android-")
    appcore.BASE = tmp
    appcore.RULES = os.path.join(tmp, "panel_settings.json")
    check(appcore.slot_dir(1) == tmp, "аккаунт 1 - корень папки")
    check(appcore.slot_dir(3) == os.path.join(tmp, "slots", "3"), "аккаунт 3 - slots/3")

    appcore.save_settings(1, login="a@b.ru", char="Деркалион", point="bosses", travel="stone",
                          skip=["epic"], regions=[10, 11], sigil=True, post=["vip", "bank"],
                          difficulty="NORMAL", item_rules={"Меч": "sell"})
    s1 = appcore.load_settings(1)
    check(s1["login"] == "a@b.ru" and s1["char"] == "Деркалион", "настройки аккаунта 1 записаны")
    check(s1["item_rules"] == {"Меч": "sell"}, "правила предметов лежат в общем файле")

    appcore.seed_settings(2)
    s2 = appcore.load_settings(2)
    check(s2.get("char") is None and s2.get("login") is None, "новый аккаунт не получил чужой логин/персонажа")
    check(s2.get("regions") == [10, 11] and s2.get("point") == "bosses", "остальные настройки скопированы")
    check(s2.get("item_rules") == {"Меч": "sell"}, "правила предметов - общие для всех аккаунтов")

    appcore.save_settings(2, login="c@d.ru")
    check(appcore.load_settings(1)["login"] == "a@b.ru", "аккаунты не затирают друг друга")
    check(appcore.load_settings(2)["item_rules"] == {"Меч": "sell"}, "общие правила не пропали у аккаунта 2")

    print("3) аргументы бота - как у окна на ПК (panel.start)")
    args = appcore.build_args(appcore.load_settings(1))
    check(args[:2] == ["--login=a@b.ru", "--world=0"], "логин и --world=0")
    check("--char=Деркалион" in args, "--char только когда персонаж выбран")
    check(args[args.index("--dungeon=bosses") + 1] == "--repeat", "--repeat после --dungeon")
    check("--skip=epic" in args and "--regions=10,11" in args, "--skip и --regions")
    check("--stone" in args and "--nosigil" not in args, "--stone при камне; сигил включён - --nosigil нет")
    check("--post=vip,bank" in args, "--post из галочек")
    check("--difficulty" not in args, "обычная сложность - ключа нет")

    deep = {"login": "x@y", "travel": "walk", "sigil": False, "difficulty": "GODLIKE",
            "skip": ["stun", "epic"], "regions": [12], "post": [], "point": "nearest"}
    args = appcore.build_args(deep)
    check("--nosigil" in args and "--difficulty=GODLIKE" in args and "--post=none" in args,
          "--nosigil, --difficulty=GODLIKE, --post=none")
    check("--stone" not in args and "--skip=stun,epic" in args, "пешком без --stone; --skip по порядку галочек")

    empty = appcore.build_args({})
    check(empty == ["--login=", "--world=0", "--dungeon=all", "--repeat", "--skip=epic", "--stone",
                    "--post=vip,crystals,sell,bank"], f"значения по умолчанию: {empty}")

    print("4) status.json, кнопки, капча, журнал")
    appcore.write_json(appcore.slot_path(1, "status.json"),
                       {"running": True, "updated": time.time(), "phase": "бой",
                        "world": {"map": 12, "region": "Даркар", "map_name": "Альмерик", "node": 31535,
                                  "turns": [3, 30]},
                        "region_progress": {"map": 12, "done": 3, "total": 45},
                        "captcha": None})
    st = appcore.status(1)
    check(appcore.running(1) and appcore.region_percent(st["region_progress"]) == 7, "status.json читается")
    appcore.write_json(appcore.slot_path(1, "status.json"),
                       {"running": True, "updated": time.time() - 60, "phase": "бой"})
    check(not appcore.running(1), "status.json старше 15 с - бот считается остановленным")

    appcore.stop(1)
    check(os.path.isfile(appcore.slot_path(1, "stop.flag")), "стоп пишет stop.flag")
    appcore.clear_stop(1)
    check(not os.path.exists(appcore.slot_path(1, "stop.flag")), "запуск стирает stop.flag")

    check(appcore.answer_captcha(1, " 1234 ") and
          open(appcore.slot_path(1, "captcha_answer.txt"), encoding="utf-8").read() == "1234",
          "ответ капчи пишется в captcha_answer.txt")
    check(appcore.captcha_path({"captcha": {"path": os.path.join(tmp, "нет.png")}}) is None,
          "битая/пропавшая картинка капчи не роняет окно")

    with open(appcore.slot_path(1, "probe_log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(f"[строка {i}]" for i in range(500)) + "\n")
    tail = appcore.log_tail(1, 200)
    check("[строка 499]" in tail and "[строка 0]" not in tail, "журнал: показываются последние записи")

    print("5) accounts.json (пароль вне Windows - base64, как в ovk/secret_store)")
    from ovk import secret_store
    secret_store.FILE = os.path.join(tmp, "accounts.json")
    appcore.remember("a@b.ru", "секрет")
    check(appcore.has_password("a@b.ru"), "пароль записан")
    check("a@b.ru" in appcore.logins(), "логин в списке")
    raw = json.load(open(os.path.join(tmp, "accounts.json"), encoding="utf-8"))
    enc = raw["accounts"]["a@b.ru"]["password"]
    check("секрет" not in enc, "пароль не лежит открытым текстом")
    appcore.forget("a@b.ru")
    check(not appcore.has_password("a@b.ru"), "«Забыть пароль» стирает пароль")
    check(secret_store.password("a@b.ru") is None, "ovk/secret_store на этой платформе работает")

    print("6) выводы и мелочи")
    check(appcore.mask_login("mkr.one@mail.ru") == "mkr***@mail.ru", "почта маскируется в интерфейсе")
    check(appcore.mask_text("пишите на a@b.ru") == "пишите на a***@b.ru", "почта в журнале маскируется")
    check(appcore.fmt_money(12345) == "1 з 23 с 45 м" and appcore.fmt_money(0) == "0 м", "деньги")
    check(appcore.fmt_duration(3700) == "1 ч 01 мин", "длительность")
    check(appcore.fmt_secs(125) == "2:05", "секунды")

    print("7) botproc без Kivy")
    bot = botproc.BotProcess()
    check(not bot.alive() and not bot.bot_alive(2), "чужого бота нет - «не работает»")
    check(bot.own_pid() is None and bot.last_code is None, "BotProcess: own_pid/last_code без запуска")
    from ovk import token_keep as _tk
    check(hasattr(botproc.Keeper, "poll") and hasattr(botproc.Keeper, "wait")
          and hasattr(botproc.Keeper, "kill"), "у Keeper есть интерфейс Popen (poll/wait/kill)")
    real_popen, real_fork, real_android = botproc.Keeper._popen, botproc.Keeper._fork, appcore.is_android

    def fake_start(self, args, env):
        self._got = (list(args), dict(env))
        self.returncode = 0

    try:
        botproc.Keeper._popen = fake_start
        appcore.is_android = lambda: False
        keeper = botproc.start_keeper(2, "a@b.ru")
    finally:
        botproc.Keeper._popen, botproc.Keeper._fork = real_popen, real_fork
        appcore.is_android = real_android
    check(isinstance(keeper, botproc.Keeper) and keeper.slot == 2 and
          keeper._got[0] == ["--no-prompt", "--keep-token", "--login=a@b.ru"] and
          keeper._got[1].get("OVK_SLOT") == "2" and keeper._got[1].get("OVK_NO_PROMPT") == "1",
          "start_keeper передаёт те же ключи, что окно на ПК (--no-prompt --keep-token --login, OVK_SLOT)")
    check(keeper.poll() == 0 and keeper.wait(1) == 0, "Keeper: poll/wait возвращают код выхода")

    print("8) токен входа (auth_token.json): info / describe / alive по владельцу")
    check(appcore.token_info(1) is None and not appcore.token_alive(1),
          "без токена: token_info None, token_alive False")
    check("токена нет" in appcore.token_text(1), "token_text без токена подсказывает про сайт")
    appcore.write_json(appcore.slot_path(1, "auth_token.json"),
                       {"token": "секрет", "login": "a@b.ru", "source": "site", "saved_at": time.time()})
    info = appcore.token_info(1)
    check(info and info["login"] == "a@b.ru" and "token" not in info,
          "token_info не показывает сам токен")
    check(appcore.token_alive(1) and appcore.token_alive(1, "a@b.ru") and
          appcore.token_alive(1, " A@B.RU "), "живой токен признан; владелец сверяется без регистра")
    check(not appcore.token_alive(1, "other@x.ru"), "чужой логин не проходит по токену")
    check("токен сайта" in appcore.token_text(1), "token_text показывает состояние токена")
    appcore.write_json(appcore.slot_path(1, "auth_token.json"),
                       {"token": "секрет", "login": "a@b.ru", "source": "game",
                        "saved_at": time.time() - _tk.KEEP_AFTER - 60})
    tok = appcore.token_info(1)
    check(_tk.alive(tok) and _tk.due(tok), "игровой токен старше 2 ч: жив и пора продлевать")
    appcore.write_json(appcore.slot_path(1, "auth_token.json"),
                       {"token": "секрет", "login": "a@b.ru", "source": "game",
                        "saved_at": time.time() - 10 * 86400})
    check(not appcore.token_alive(1) and "истёк" in appcore.token_text(1), "истёкший токен не считается живым")

    print("9) предметы и навыки (items_seen.json / skills_seen.json)")
    appcore.write_json(os.path.join(tmp, "items_seen.json"), {
        "Осколки алмаза": {"cat": "resource", "flags": 4},
        "Меч героя": {"cat": "gear", "flags": 0},
        "Зелье силы": {"cat": "potion", "flags": 0},
    })
    seen_items = appcore.items_seen()
    check(set(seen_items) == {"Осколки алмаза", "Меч героя", "Зелье силы"}, "items_seen читает общий файл")
    appcore.write_json(os.path.join(tmp, "skills_seen.json"),
                       {"3": {"chars": ["Деркалион"], "skills": {"1001": "ABILITY_FIRE_BALL", "1002": "ABILITY_SHIELD"}},
                        "1": {"chars": ["Ведьмачка"], "skills": {"2001": "ABILITY_HEX"}}})
    seen_skills = appcore.skills_seen()
    check(set(seen_skills) == {"3", "1"}, "skills_seen читает файл классов")
    labels, mine = appcore.skill_class_labels(seen_skills, "деркалион")
    check(labels.get("Дриада (Деркалион)") == "3" and mine == "Дриада (Деркалион)",
          "класс персонажа находится по имени (без регистра), подпись с классом")
    _l2, mine2 = appcore.skill_class_labels(seen_skills, "Неизвестный")
    check(mine2 is None and any("Ведьма" in x for x in labels), "незнакомый персонаж - класс не подобран")
    lbl = appcore.skill_label("1001", "ABILITY_TEST")
    check(isinstance(lbl, str) and lbl and not lbl.startswith("ABILITY_"),
          "skill_label даёт человеческое имя умения")
    lbl2 = appcore.skill_label(999999, "ABILITY_FIRE_BALL")
    check(lbl2 == "Fire ball", f"skill_label без перевода: {lbl2}")

    print("10) статистика, итог дня, правила окна")
    from ovk import farm_stats
    today = farm_stats._today()
    appcore.write_json(appcore.slot_path(1, "stats.json"), {
        "running": False, "updated": time.time(),
        "days": {today: {"passed": 7, "deaths": 2, "kills": 48, "restarts": 1, "gold_sold": 12345,
                         "bank_visits": 3, "run_seconds": 3700, "failed": 1, "skipped": 0, "laps": 0,
                         "rooms": 10, "sigils": 1, "services": 0, "sold": 4, "vip_chests": 0,
                         "crystals": 0, "loc_seconds": 600, "timed_locs": 5}},
        "session": {"passed": 7, "run_seconds": 3600}, "current": None})
    day, session, _cur = appcore.stats_snapshot(1)
    check(day.get("passed") == 7 and session.get("passed") == 7, "stats_snapshot читает сегодня и сессию")
    check(appcore.day_line(1).startswith("Сегодня: 7 лок.") and "смертей 2" in appcore.day_line(1),
          "day_line: четвёртая строка сводки")
    report = appcore.daily_report_text()
    check(report.startswith("итог дня") and "Акк 1" in report and "a***@b.ru" in report and
          "7 лок." in report, "daily_report_text: итог дня по аккаунтам, почта замаскирована")
    appcore.save_settings(1, item_rules={"Меч героя": "sell"})
    merged = appcore.rules_set(watchdog=False, tg_on=True, tg_chat="123", tg_hour=9, vk_on=False)
    check(appcore.rules().get("tg_chat") == "123" and merged.get("watchdog") is False,
          "rules_set дописывает общие настройки окна")
    check("item_rules" not in appcore.rules() or appcore.rules().get("item_rules") == {"Меч героя": "sell"},
          "rules_set не теряет правила предметов")
    check(appcore.tell_on({"tg_on": False, "vk_on": True}) and not appcore.tell_on({"tg_on": False}),
          "tell_on: хоть один канал включён")
    check(appcore.tell(1, "проверка", {"tg_on": False, "vk_on": False}) is False,
          "tell без включённых каналов ничего не шлёт и не падает")
    appcore.rules_set(tg_on=False, vk_on=False, tg_chat="", vk_peer="")
    check("с" in appcore.fmt_pause(45) and "мин" in appcore.fmt_pause(120), "fmt_pause по-человечески")
    appcore.slot_note(1, "тест сторожа")
    with open(appcore.slot_path(1, "probe_log.txt"), encoding="utf-8") as f:
        check("[сторож] тест сторожа" in f.read(), "slot_note пишет строку в журнал аккаунта")
    appcore.set_view_flag(1, True)
    check(appcore.view_flag_on(1), "set_view_flag(True) создаёт view.flag")
    appcore.set_view_flag(1, False)
    check(not appcore.view_flag_on(1), "set_view_flag(False) снимает view.flag")

    print("11) константы интерфейса (как в panel.py)")
    check(len(appcore.TABS) == 7 and appcore.TABS == ("Сводка", "Фарм", "Бой", "Герой", "Локации",
                                                      "Постфарм", "Аккаунт"), "7 вкладок в том же порядке")
    check(len(appcore.POST_TOGGLES) == 6 and len(appcore.VIEWS) == 3 and len(appcore.DIFFICULTY_OPTIONS) == 4
          and len(appcore.DUNGEON_MODES) == 3 and len(appcore.SKIP_TOGGLES) == 6,
          "тумблеры постфарма, виды, сложности, режимы, пропуски")
    check(appcore.CLASS_NAMES["3"] == "Дриада" and appcore.PET_FIRST and
          appcore.PET_WOLVES not in dict(appcore.PET_FIRST), "классы и герои дриады")
    check(appcore.KEEP_CHECK > 0 and appcore.SUPERVISE_EVERY > 0 and len(appcore.TG_HOURS) == 24
          and appcore.PLATINUM_K == 10000, "интервалы сторожа/входа и часы итога дня")

    print("12) встроенная самопроверка appcore")
    bad = appcore.selfcheck()
    check(not bad, "appcore.selfcheck: " + ("ok" if not bad else "; ".join(bad)))

    shutil.rmtree(tmp, ignore_errors=True)
    print("\nвсё проверено: ядро Android-окна готово")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("\nОШИБКА:", e)
        sys.exit(1)
