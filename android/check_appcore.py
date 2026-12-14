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
    for name in ("main.py", "botproc.py", "appcore.py"):
        py_compile.compile(os.path.join(HERE, name), doraise=True,
                           cfile=os.path.join(tempfile.mkdtemp(), name + "c"))
    check(True, "main.py, botproc.py, appcore.py компилируются")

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

    print("8) встроенная самопроверка appcore")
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
