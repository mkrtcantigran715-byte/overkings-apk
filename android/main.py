"""Окно Overkings для Android (Kivy): те же 7 разделов, что у panel.py на ПК, и те же файлы бота.

Запуск бота - дочерним процессом (botproc.py), общение только через файлы:
status.json, stop.flag, captcha_answer.txt, probe_log.txt. Поэтому окно можно закрыть, а бот
продолжит работать - при следующем запуске окно увидит его по status.json.

Сборка: buildozer android debug (см. README-apk.txt). Исходники бота в эту папку кладёт sync_bot.py.
"""
import os
import time

from kivy.config import Config

Config.set("graphics", "width", "430")
Config.set("graphics", "height", "900")

from kivy.app import App                                    # noqa: E402
from kivy.clock import Clock                                # noqa: E402
from kivy.core.window import Window                         # noqa: E402
from kivy.graphics import Color, Rectangle, RoundedRectangle  # noqa: E402
from kivy.metrics import dp, sp                             # noqa: E402
from kivy.uix.behaviors import ButtonBehavior, ToggleButtonBehavior  # noqa: E402
from kivy.uix.boxlayout import BoxLayout                    # noqa: E402
from kivy.uix.gridlayout import GridLayout                  # noqa: E402
from kivy.uix.image import Image                            # noqa: E402
from kivy.uix.label import Label                            # noqa: E402
from kivy.uix.popup import Popup                            # noqa: E402
from kivy.uix.scrollview import ScrollView                  # noqa: E402
from kivy.uix.spinner import Spinner                        # noqa: E402
from kivy.uix.textinput import TextInput                    # noqa: E402

import appcore                                              # noqa: E402
import botproc                                              # noqa: E402

# палитра - как у окна на ПК (panel.py)
C = {
    "bg": "#0d0a07", "side": "#0a0805", "card": "#17120c", "border": "#4a3820",
    "border_soft": "#2e2416", "accent": "#d4a64a", "accent_hover": "#e8bf63",
    "on_accent": "#1c1307", "text": "#e9dcc0", "muted": "#9b8a69",
    "field": "#221a11", "field_hover": "#30251a", "good": "#7fd07a",
    "warn": "#e8a23a", "danger": "#d2603f",
}


def rgba(hexcolor, alpha=1.0):
    h = hexcolor.lstrip("#")
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0, alpha)


def lighten(color, k=0.10):
    return (min(1.0, color[0] + k), min(1.0, color[1] + k), min(1.0, color[2] + k), color[3])


class Wrap(Label):
    """Текст в несколько строк: высота растёт по содержимому (карточка сама подстраивается)."""

    def __init__(self, **kw):
        kw.setdefault("halign", "left")
        kw.setdefault("valign", "top")
        kw.setdefault("font_size", sp(12))
        kw.setdefault("color", rgba(C["text"]))
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(16))
        super().__init__(**kw)
        self.bind(width=self._on_width, texture_size=self._on_texture)
        self._on_width()

    def _on_width(self, *_):
        self.text_size = (max(dp(60), self.width), None)

    def _on_texture(self, *_):
        h = max(dp(15), self.texture_size[1] + dp(2))
        if abs(self.height - h) > 0.5:
            self.height = h


class Flat(ButtonBehavior, Label):
    """Плоская кнопка с закруглённым фоном (у Kivy кнопки по умолчанию с картинкой)."""

    def __init__(self, text="", bg=None, fg=None, radius=8, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(38))
        kw.setdefault("font_size", sp(13))
        kw.setdefault("bold", True)
        super().__init__(text=text, color=rgba(fg or C["text"]),
                         halign="center", valign="middle", **kw)
        self._bg = rgba(bg or C["field"])
        self._bg_down = lighten(self._bg, 0.12)
        with self.canvas.before:
            self._color = Color(*self._bg)
            self._rect = RoundedRectangle(radius=[dp(radius)])
        self.bind(pos=self._place, size=self._place)
        self.bind(state=self._state)
        self.bind(size=self._text_width)
        self._text_width()

    def _place(self, *_):
        self._rect.pos = (self.x, self.y)
        self._rect.size = self.size

    def _state(self, *_):
        self._color.rgba = self._bg_down if self.state == "down" else self._bg

    def _text_width(self, *_):
        self.text_size = (max(dp(20), self.width - dp(12)), self.height)


class Toggle(ToggleButtonBehavior, Label):
    """Переключатель: нажатый - золотой фон (как в окне на ПК)."""

    def __init__(self, text="", **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(38))
        kw.setdefault("font_size", sp(12))
        kw.setdefault("halign", "left")
        kw.setdefault("valign", "middle")
        kw.setdefault("padding", (dp(10), 0, dp(10), 0))
        super().__init__(text=text, color=rgba(C["text"]), **kw)
        self._bg_off, self._bg_on = rgba(C["field"]), rgba(C["accent"])
        with self.canvas.before:
            self._color = Color(*self._bg_off)
            self._rect = RoundedRectangle(radius=[dp(8)])
        self.bind(pos=self._place, size=self._place)
        self.bind(state=self._state)
        self.bind(size=self._text_width)
        self._text_width()

    def _place(self, *_):
        self._rect.pos = (self.x, self.y)
        self._rect.size = self.size

    def _state(self, *_):
        on = self.state == "down"
        self._color.rgba = self._bg_on if on else self._bg_off
        self.color = rgba(C["on_accent"] if on else C["text"])

    def _text_width(self, *_):
        self.text_size = (max(dp(20), self.width - dp(20)), self.height)


class Card(BoxLayout):
    """Карточка раздела: заголовок + содержимое, высота по содержимому."""

    def __init__(self, title="", **kw):
        kw.setdefault("orientation", "vertical")
        kw.setdefault("size_hint_y", None)
        kw.setdefault("padding", (dp(10), dp(8), dp(10), dp(10)))
        kw.setdefault("spacing", dp(6))
        super().__init__(**kw)
        self.bind(minimum_height=self.setter("height"))
        with self.canvas.before:
            self._color = Color(*rgba(C["card"]))
            self._rect = RoundedRectangle(radius=[dp(10)])
        self.bind(pos=self._place, size=self._place)
        if title:
            lab = Label(text=title, color=rgba(C["accent"]), bold=True, font_size=sp(11),
                        size_hint_y=None, height=dp(18), halign="left", valign="middle")
            lab.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
            self.add_widget(lab)

    def _place(self, *_):
        self._rect.pos = (self.x, self.y)
        self._rect.size = self.size


class Field(TextInput):
    def __init__(self, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(40))
        kw.setdefault("multiline", False)
        kw.setdefault("background_normal", "")
        kw.setdefault("background_active", "")
        kw.setdefault("background_color", rgba(C["field"]))
        kw.setdefault("foreground_color", rgba(C["text"]))
        kw.setdefault("cursor_color", rgba(C["accent"]))
        kw.setdefault("hint_text_color", rgba(C["muted"]))
        kw.setdefault("font_size", sp(14))
        kw.setdefault("padding", (dp(10), dp(10), dp(10), dp(10)))
        super().__init__(**kw)


class Pick(Spinner):
    def __init__(self, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(34))
        kw.setdefault("background_normal", "")
        kw.setdefault("background_down", "")
        kw.setdefault("background_color", rgba(C["field"]))
        kw.setdefault("color", rgba(C["text"]))
        kw.setdefault("font_size", sp(13))
        super().__init__(**kw)


def tail_lines(text, count=18):
    lines = [line.rstrip() for line in str(text or "").splitlines() if line.strip()]
    return "\n".join(lines[-count:])


class OverkingsApp(App):
    title = "Overkings"

    # ---- жизненный цикл ----
    def build(self):
        Window.clearcolor = rgba(C["bg"])
        Window.softinput_mode = "below_target"
        self.slot = 1
        self.s = {}
        self.tab = appcore.START_TAB
        self.bot = botproc.BotProcess()
        self._busy = False
        self._stats_at = 0.0
        self._log_key = None
        self._cap_slot = None
        self._acc_key = None

        root = BoxLayout(orientation="vertical")
        root.add_widget(self._build_top())
        self.banner = self._build_banner()
        root.add_widget(self.banner)
        root.add_widget(self._build_tabs())

        self.content = BoxLayout()
        self.screens = {}
        for name in appcore.TABS:
            scroll = ScrollView(bar_width=dp(3), do_scroll_x=False)
            box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(8),
                            padding=(dp(8), dp(8), dp(8), dp(14)))
            box.bind(minimum_height=box.setter("height"))
            scroll.add_widget(box)
            self.screens[name] = scroll
            getattr(self, "tab_" + {
                "Сводка": "summary", "Фарм": "farm", "Бой": "fight", "Герой": "hero",
                "Локации": "places", "Постфарм": "post", "Аккаунт": "account"}[name])(box)
        root.add_widget(self.content)
        root.add_widget(self._build_bottom())

        self.apply_settings()
        self.show_tab(self.tab)
        Clock.schedule_interval(self.tick, 0.5)
        return root

    def on_start(self):
        self.keep_awake()

    def on_resume(self):
        self.keep_awake()
        self.apply_settings()

    def on_pause(self):
        return True          # окно ушло в фон - бот продолжает работать в своём процессе

    def keep_awake(self):
        try:
            from jnius import autoclass
            activity = autoclass("org.kivy.android.PythonActivity").mActivity
            params = autoclass("android.view.WindowManager$LayoutParams")
            activity.getWindow().addFlags(params.FLAG_KEEP_SCREEN_ON)
        except Exception:          # noqa: BLE001 - на ПК jnius нет, это нормально
            pass

    # ---- шапка ----
    def _build_top(self):
        box = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(58),
                        padding=(dp(10), dp(4), dp(10), dp(2)), spacing=dp(2))
        with box.canvas.before:
            Color(*rgba(C["side"]))
            self._top_rect = Rectangle()
        box.bind(pos=self._top_place, size=self._top_place)
        row = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(26))
        title = Label(text="OVERKINGS", color=rgba(C["accent"]), bold=True, font_size=sp(17),
                      halign="left", valign="middle", size_hint_x=0.55)
        title.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
        self.head_acc = Label(text="", color=rgba(C["muted"]), font_size=sp(10),
                              halign="right", valign="middle")
        self.head_acc.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
        row.add_widget(title)
        row.add_widget(self.head_acc)
        box.add_widget(row)

        chips = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(28), spacing=dp(4))
        self.chips = []
        for n in range(1, appcore.MAX_SLOTS + 1):
            chip = Flat(text=str(n), height=dp(26), radius=6, font_size=sp(12))
            chip.bind(on_release=lambda _w, k=n: self.switch_slot(k))
            chips.add_widget(chip)
            self.chips.append(chip)
        chips.add_widget(BoxLayout())
        box.add_widget(chips)
        return box

    def _top_place(self, box, *_):
        self._top_rect.pos = (box.x, box.y)
        self._top_rect.size = box.size

    # ---- вкладки ----
    def _build_tabs(self):
        scroll = ScrollView(size_hint_y=None, height=dp(40), do_scroll_x=True, do_scroll_y=False,
                            bar_width=0)
        bar = BoxLayout(orientation="horizontal", size_hint=(None, 1), spacing=dp(4),
                        padding=(dp(8), dp(2)))
        self.tab_btns = {}
        for name in appcore.TABS:
            btn = Flat(text=name, height=dp(32), radius=7, font_size=sp(12))
            btn.bind(on_release=lambda _w, n=name: self.show_tab(n))
            bar.add_widget(btn)
            self.tab_btns[name] = btn
        bar.width = len(appcore.TABS) * dp(84) + 2 * dp(8) + len(appcore.TABS) * dp(4)
        scroll.add_widget(bar)
        return scroll

    def show_tab(self, name):
        self.tab = name
        self.content.clear_widgets()
        self.content.add_widget(self.screens[name])
        for tab_name, btn in self.tab_btns.items():
            on = tab_name == name
            btn._bg = rgba(C["accent"] if on else C["field"])
            btn._bg_down = lighten(btn._bg, 0.12)
            btn.color = rgba(C["on_accent"] if on else C["muted"])
            btn._state()
        self.tick(0)

    # ---- капча ----
    def _build_banner(self):
        box = BoxLayout(size_hint_y=None, height=0, padding=(dp(8), 0))
        self.cap_btn = Flat(text="", bg=C["danger"], fg="#ffffff", height=dp(40), radius=8,
                            font_size=sp(13))
        self.cap_btn.bind(on_release=lambda _w: self.open_captcha(self._cap_slot or self.slot))
        box.add_widget(self.cap_btn)
        return box

    def open_captcha(self, slot):
        path = appcore.captcha_path(appcore.status(slot))
        if not path:
            self.toast("Картинки капчи уже нет - бот обновил состояние")
            return
        box = BoxLayout(orientation="vertical", spacing=dp(8), padding=dp(8))
        box.add_widget(Image(source=path, allow_stretch=True, keep_ratio=True))
        field = Field(hint_text="ответ с картинки")
        box.add_widget(field)
        buttons = BoxLayout(size_hint_y=None, height=dp(42), spacing=dp(8))
        send = Flat(text="Отправить", bg=C["accent"], fg=C["on_accent"])
        cancel = Flat(text="Отмена")
        popup = Popup(title=f"Капча · аккаунт {slot}", content=box, size_hint=(0.94, 0.8),
                      auto_dismiss=False, separator_color=rgba(C["accent"]))

        def do_send(*_a):
            if appcore.answer_captcha(slot, field.text):
                popup.dismiss()
                self.toast("Ответ отправлен боту")
            else:
                self.toast("Не смог записать ответ - попробуйте ещё раз")

        send.bind(on_release=do_send)
        cancel.bind(on_release=lambda *_a: popup.dismiss())
        buttons.add_widget(send)
        buttons.add_widget(cancel)
        box.add_widget(buttons)
        popup.open()

    # ---- низ: СТАРТ/СТОП ----
    def _build_bottom(self):
        box = BoxLayout(size_hint_y=None, height=dp(62), padding=(dp(8), dp(6), dp(8), dp(10)),
                        spacing=dp(8))
        with box.canvas.before:
            Color(*rgba(C["side"]))
            self._bot_rect = Rectangle()
        box.bind(pos=self._bot_place, size=self._bot_place)
        self.run_btn = Flat(text="СТАРТ", bg=C["accent"], fg=C["on_accent"],
                            size_hint_x=0.66, height=dp(46), radius=10, font_size=sp(15))
        self.run_btn.bind(on_release=lambda _w: self.toggle_run())
        self.kill_btn = Flat(text="Прервать", bg=C["danger"], fg="#ffffff",
                             size_hint_x=0.34, height=dp(46), radius=10)
        self.kill_btn.bind(on_release=lambda _w: self.kill_bot())
        box.add_widget(self.run_btn)
        box.add_widget(self.kill_btn)
        self.bottom_box = box
        return box

    def _bot_place(self, box, *_):
        self._bot_rect.pos = (box.x, box.y)
        self._bot_rect.size = box.size

    def _plain(self, text="", **kw):
        """Подпись слева в строке (text_size по ширине, иначе Kivy центрирует текст)."""
        kw.setdefault("color", rgba(C["text"]))
        kw.setdefault("font_size", sp(12))
        lab = Label(text=text, halign="left", valign="middle", **kw)
        lab.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
        return lab

    # ---- разделы ----
    def _card(self, parent, title=""):
        card = Card(title)
        parent.add_widget(card)
        return card

    def _row(self, parent, height=None):
        row = BoxLayout(orientation="horizontal", size_hint_y=None, height=height or dp(40),
                        spacing=dp(8))
        parent.add_widget(row)
        return row

    def _label(self, parent, text="", color=None, size=12, bold=False):
        lab = Wrap(text=text, color=rgba(color or C["text"]), font_size=sp(size), bold=bold)
        parent.add_widget(lab)
        return lab

    def tab_summary(self, box):
        self.sum_rows = {}
        for n in range(1, appcore.MAX_SLOTS + 1):
            card = self._card(box, f"АККАУНТ {n}")
            who = self._label(card, "", size=12, bold=True)
            pill = Label(text="", halign="left", valign="middle", size_hint_y=None, height=dp(18),
                         color=rgba(C["muted"]), font_size=sp(11), bold=True)
            pill.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
            card.add_widget(pill)
            lines = [self._label(card, "", size=11) for _ in range(3)]
            btns = self._row(card, dp(38))
            run = Flat(text="Старт", height=dp(34), radius=7)
            run.bind(on_release=lambda _w, k=n: self.summary_toggle(k))
            show = Flat(text="Открыть", height=dp(34), radius=7)
            show.bind(on_release=lambda _w, k=n: (self.switch_slot(k), self.show_tab("Фарм")))
            btns.add_widget(run)
            btns.add_widget(show)
            self.sum_rows[n] = (who, pill, lines, run)

    def tab_farm(self, box):
        c = self._card(box, "МАРШРУТ РЕГИОНОВ")
        self._label(c, "По порядку; пустые ячейки пропускаются.", color=C["muted"], size=11)
        names = [appcore.NONE] + [name for _map, name in appcore.REGION_LIST]
        grid = GridLayout(cols=2, size_hint_y=None, spacing=dp(4))
        grid.bind(minimum_height=grid.setter("height"))
        self.route_spinners = []
        for i in range(8):
            cell = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(36),
                             spacing=dp(4))
            num = Label(text=str(i + 1), size_hint=(None, 1), width=dp(16),
                        color=rgba(C["accent"]), bold=True, font_size=sp(12))
            pick = Pick(text=appcore.NONE, values=names, size_hint_x=1)
            pick.bind(text=lambda _w, _v: self._route_changed())
            cell.add_widget(num)
            cell.add_widget(pick)
            grid.add_widget(cell)
            self.route_spinners.append(pick)
        c.add_widget(grid)

        c = self._card(box, "ЧТО ФАРМИТЬ")
        row = self._row(c, dp(36))
        row.add_widget(self._plain("Данжи"))
        self.point_spinner = Pick(text="Все по очереди", values=[ru for _c, ru in appcore.DUNGEON_MODES],
                                  size_hint_x=0.6)
        self.point_spinner.bind(text=lambda _w, _v: self._point_changed())
        row.add_widget(self.point_spinner)

        c = self._card(box, "СЛОЖНОСТЬ (ПРОРОЧЕСТВА)")
        row = self._row(c, dp(36))
        row.add_widget(self._plain("Сложность подземелий"))
        self.diff_spinner = Pick(text="Обычная", values=[ru for _c, ru in appcore.DIFFICULTY_OPTIONS],
                                 size_hint_x=0.55)
        self.diff_spinner.bind(text=lambda _w, _v: self._diff_changed())
        row.add_widget(self.diff_spinner)

        c = self._card(box, "ПЕРЕХОД В ЗОНЫ")
        row = self._row(c, dp(38))
        self.travel_stone = Toggle(text="С камнем телепорта", group="travel", allow_no_selection=False)
        self.travel_walk = Toggle(text="Без камня (пешком)", group="travel", allow_no_selection=False)
        self.travel_stone.bind(on_release=lambda *_a: self._travel_changed())
        self.travel_walk.bind(on_release=lambda *_a: self._travel_changed())
        row.add_widget(self.travel_stone)
        row.add_widget(self.travel_walk)

        c = self._card(box, "НЕ ФАРМИТЬ ДАНЖИ")
        grid = GridLayout(cols=2, size_hint_y=None, spacing=dp(4))
        grid.bind(minimum_height=grid.setter("height"))
        self.skip_toggles = {}
        for key, text in appcore.SKIP_TOGGLES:
            t = Toggle(text=text, height=dp(34))
            t.bind(on_release=lambda *_a: self._skip_changed())
            grid.add_widget(t)
            self.skip_toggles[key] = t
        c.add_widget(grid)

        c = self._card(box, "СТАТИСТИКА")
        self.stats_labels = [self._label(c, "", size=12 if i == 0 else 11,
                                         bold=i == 0,
                                         color=C["text"] if i != 1 else C["muted"])
                             for i in range(4)]

        c = self._card(box, "ЖУРНАЛ · ДОБЫЧА · ИНВЕНТАРЬ")
        row = self._row(c, dp(34))
        self.view_btns = {}
        for name, short in zip(appcore.VIEWS, ("Журнал", "Добыча", "Сумка")):
            btn = Flat(text=short, height=dp(30), radius=7, font_size=sp(11))
            btn.bind(on_release=lambda _w, n=name: self.set_view(n))
            row.add_widget(btn)
            self.view_btns[name] = btn
        self.view_label = Label(text="", color=rgba(C["text"]), font_size=sp(10),
                                halign="left", valign="top", size_hint_y=None, height=dp(330))
        self.view_label.bind(width=lambda w, _v: setattr(w, "text_size", (w.width, None)))
        c.add_widget(self.view_label)

        c = self._card(box, "СОСТОЯНИЕ")
        self.farm_state = [self._label(c, "", size=11) for _ in range(3)]
        self.farm_state[0].color = rgba(C["accent"])

    def tab_fight(self, box):
        c = self._card(box, "БОЙ")
        self.sigil_toggle = Toggle(text="Призывать сигил", height=dp(36))
        self.sigil_toggle.bind(on_release=lambda *_a: self.save(sigil=self.sigil_toggle.state == "down"))
        c.add_widget(self.sigil_toggle)
        self.zigzag_toggle = Toggle(text="Бежать зигзагом", height=dp(36))
        self.zigzag_toggle.bind(on_release=lambda *_a: self.save(run_zigzag=self.zigzag_toggle.state == "down"))
        c.add_widget(self.zigzag_toggle)
        self.killall_toggle = Toggle(text="Собрать всех и убить", height=dp(36))
        self.killall_toggle.bind(on_release=lambda *_a: self.save(kill_all_at_end=self.killall_toggle.state == "down"))
        c.add_widget(self.killall_toggle)

        c = self._card(box, "СОСТОЯНИЕ БОЯ")
        self.fight_state = [self._label(c, "", size=11) for _ in range(4)]

    def tab_hero(self, box):
        c = self._card(box, "ПЕРСОНАЖ")
        row = self._row(c, dp(38))
        self.char_spinner = Pick(text="", values=[""], size_hint_x=0.7)
        self.char_spinner.bind(text=lambda _w, _v: self._char_changed())
        row.add_widget(self.char_spinner)
        reload_btn = Flat(text="Обновить", height=dp(34), radius=7, size_hint_x=0.3)
        reload_btn.bind(on_release=lambda _w: self._reload_chars(force=True))
        row.add_widget(reload_btn)
        self._label(c, "Список персонажей бот записывает при входе; без персонажа он берёт первого.",
                    color=C["muted"], size=11)

        c = self._card(box, "В ЦИФРАХ")
        self.hero_labels = [self._label(c, "", size=12 if i == 0 else 11, bold=i == 0,
                                        color=C["text"] if i != 3 else C["muted"])
                            for i in range(4)]

        c = self._card(box, "НАВЫКИ")
        self._label(c, "Выбор навыков картинками (как на ПК) в этой версии окна ещё не сделан: бот сам "
                       "ведёт бой по ролям умений. Появится в следующем обновлении APK.",
                    color=C["muted"], size=11)

    def tab_places(self, box):
        c = self._card(box, "ТЕКУЩИЙ РЕГИОН")
        self.place_title = self._label(c, "", size=12, bold=True)
        self.progress_caption = self._label(c, "", size=11)
        bar = BoxLayout(size_hint_y=None, height=dp(14), padding=(0, 0, 0, 0))
        with bar.canvas.before:
            Color(*rgba(C["field"]))
            self._pg_bg_rect = RoundedRectangle(radius=[dp(7)])
            Color(*rgba(C["accent"]))
            self._pg_fill_rect = RoundedRectangle(radius=[dp(7)])
        self._pg_box = bar
        bar.bind(pos=self._pg_place, size=self._pg_place)
        c.add_widget(bar)
        self.place_lines = [self._label(c, "", size=11) for _ in range(3)]

        c = self._card(box, "МАРШРУТ")
        self.route_text = self._label(c, "", size=11)
        self._label(c, "Карта региона, картинка боя и отдельные данжи появятся в следующих версиях APK; "
                       "маршрут и прогресс уже учитываются ботом.", color=C["muted"], size=11)

    def tab_post(self, box):
        c = self._card(box, "ПОСЛЕ ЗАЧИСТКИ РЕГИОНА")
        self._label(c, "Те же стадии, что у окна на ПК (--post): магазин, банк, VIP-сундуки, «Тёмный эфир», "
                       "разбор «Фрагментов», удаление непродаваемого.", color=C["muted"], size=11)
        self.post_toggles = {}
        for key, text in appcore.POST_TOGGLES:
            t = Toggle(text=text, height=dp(36))
            t.bind(on_release=lambda *_a: self._post_changed())
            c.add_widget(t)
            self.post_toggles[key] = t

    def tab_account(self, box):
        c = self._card(box, "ВХОД В АККАУНТ")
        row = self._row(c, dp(42))
        row.add_widget(self._plain("Почта", size_hint_x=None, width=dp(70)))
        self.login_input = Field(hint_text="почта от сайта игры")
        row.add_widget(self.login_input)
        row = self._row(c, dp(42))
        row.add_widget(self._plain("Пароль", size_hint_x=None, width=dp(70)))
        self.pass_input = Field(hint_text="пароль от сайта игры", password=True)
        row.add_widget(self.pass_input)
        row = self._row(c, dp(38))
        save_btn = Flat(text="Сохранить вход", height=dp(34), radius=7)
        save_btn.bind(on_release=lambda _w: self.save_account())
        forget_btn = Flat(text="Забыть пароль", height=dp(34), radius=7)
        forget_btn.bind(on_release=lambda _w: self.forget_account())
        row.add_widget(save_btn)
        row.add_widget(forget_btn)
        self.acc_note = self._label(c, "", size=11, color=C["muted"])

        c = self._card(box, "СОХРАНЁННЫЕ АККАУНТЫ")
        self.acc_box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(4))
        self.acc_box.bind(minimum_height=self.acc_box.setter("height"))
        c.add_widget(self.acc_box)

        c = self._card(box, "О БОТЕ")
        self._label(c, "Мобильная версия окна Overkings (Kivy). Бот - тот же probe_login.py, что на ПК: "
                       "те же файлы status.json, probe_log.txt, accounts.json. Пароль на Android хранится "
                       "в accounts.json в base64 (DPAPI есть только в Windows).",
                    color=C["muted"], size=11)
        self.path_note = self._label(c, f"Папка бота: {appcore.BASE}", color=C["muted"], size=10)

    # ---- переключение аккаунта и применение настроек ----
    def switch_slot(self, n):
        if n == self.slot:
            return
        self.slot = n
        appcore.seed_settings(n)
        self._log_key = None
        self.apply_settings()

    def apply_settings(self):
        self._busy = True
        try:
            s = self.s = appcore.load_settings(self.slot)
            regions = appcore.regions_selected(s)
            for i, pick in enumerate(self.route_spinners):
                pick.text = appcore.REGION_NAMES.get(regions[i], appcore.NONE) \
                    if i < len(regions) else appcore.NONE
            point = s.get("point") if s.get("point") in dict(appcore.DUNGEON_MODES) else "all"
            self.point_spinner.text = dict(appcore.DUNGEON_MODES)[point]
            self.diff_spinner.text = dict(appcore.DIFFICULTY_OPTIONS)[appcore.difficulty_code(s)]
            stone = (s.get("travel") or "stone") != "walk"
            self.travel_stone.state = "down" if stone else "normal"
            self.travel_walk.state = "normal" if stone else "down"
            skip = appcore.skip_selected(s)
            for key, toggle in self.skip_toggles.items():
                toggle.state = "down" if key in skip else "normal"
            post = set(appcore.post_selected(s))
            for key, toggle in self.post_toggles.items():
                toggle.state = "down" if key in post else "normal"
            self.sigil_toggle.state = "down" if s.get("sigil", True) else "normal"
            self.zigzag_toggle.state = "down" if s.get("run_zigzag") else "normal"
            self.killall_toggle.state = "down" if s.get("kill_all_at_end") else "normal"
            self.login_input.text = str(s.get("login") or "")
            self.pass_input.text = ""
            self.set_view(s.get("farm_view") if s.get("farm_view") in appcore.VIEWS else "Журнал",
                          save=False)
            self._reload_chars()
            self._account_note()
            self._paint_chips()
        finally:
            self._busy = False

    def save(self, **values):
        if self._busy:
            return
        self.s.update(values)
        try:
            appcore.save_settings(self.slot, **values)
        except OSError:
            self.toast("Не смог сохранить настройки")

    def _route_changed(self):
        if self._busy:
            return
        by_name = {name: map_id for map_id, name in appcore.REGION_LIST}
        regions = [by_name[pick.text] for pick in self.route_spinners if pick.text in by_name]
        self.save(regions=regions)

    def _point_changed(self):
        if self._busy:
            return
        code = {ru: code for code, ru in appcore.DUNGEON_MODES}.get(self.point_spinner.text, "all")
        self.save(point=code)

    def _diff_changed(self):
        if self._busy:
            return
        code = {ru: code for code, ru in appcore.DIFFICULTY_OPTIONS}.get(self.diff_spinner.text, "NORMAL")
        self.save(difficulty=code)

    def _travel_changed(self):
        if self._busy:
            return
        self.save(travel="stone" if self.travel_stone.state == "down" else "walk")

    def _skip_changed(self):
        if self._busy:
            return
        skip = [key for key, _text in appcore.SKIP_TOGGLES
                if self.skip_toggles[key].state == "down"]
        self.save(skip=skip)

    def _post_changed(self):
        if self._busy:
            return
        post = [key for key, _text in appcore.POST_TOGGLES
                if self.post_toggles[key].state == "down"]
        self.save(post=post, crystals_known=True)

    def _char_changed(self):
        if self._busy:
            return
        self.save(char=self.char_spinner.text.strip())

    def set_view(self, name, save=True):
        if name not in appcore.VIEWS:
            name = "Журнал"
        self.view_name = name
        for view, btn in self.view_btns.items():
            on = view == name
            btn._bg = rgba(C["field_hover"] if on else C["field"])
            btn._bg_down = lighten(btn._bg, 0.12)
            btn.color = rgba(C["accent"] if on else C["muted"])
            btn._state()
        self._log_key = None
        if save and not self._busy:
            self.save(farm_view=name)

    def _reload_chars(self, force=False):
        login = str((self.s or {}).get("login") or "")
        want = str((self.s or {}).get("char") or "")
        names = appcore.chars(login)
        if want and want not in names:      # персонаж из настроек виден, даже если бот его ещё не записал
            names = [want] + names
        if not names:
            names = [""]
        if not force and getattr(self, "_chars_for", None) == (login, tuple(names)):
            return
        self._chars_for = (login, tuple(names))
        self._busy = True
        try:
            self.char_spinner.values = names
            self.char_spinner.text = want if want in names else (names[0] if names else "")
        finally:
            self._busy = False

    def _paint_chips(self):
        for n, chip in enumerate(self.chips, 1):
            on = n == self.slot
            chip._bg = rgba(C["accent"] if on else C["field"])
            chip._bg_down = lighten(chip._bg, 0.12)
            chip.color = rgba(C["on_accent"] if on else C["text"])
            chip._state()
        login = appcore.mask_login(self.s.get("login") or "")
        self.head_acc.text = f"акк {self.slot} · {login}" if login else f"акк {self.slot}"

    # ---- запуск и остановка ----
    def alive(self, n=None):
        n = self.slot if n is None else n
        return self.bot.bot_alive(n) or appcore.running(n)

    def toggle_run(self):
        if self.alive():
            self.stop_bot()
        else:
            self.start_bot()

    def start_bot(self):
        login = str((self.s or {}).get("login") or "").strip()
        if not login:
            self.show_tab("Аккаунт")
            self.toast("Сначала введите почту и пароль на вкладке «Аккаунт»")
            return
        if not appcore.has_password(login) and not appcore.token_alive(self.slot):
            self.show_tab("Аккаунт")
            self.toast("Нет пароля и нет живого токена: бот не сможет войти. Нажмите «Сохранить вход».")
            return
        other = self.bot.slot if self.bot.alive() else None
        if other is not None and other != self.slot:
            self.toast(f"Сейчас работает аккаунт {other}. Остановите его и запустите этот.")
            return
        for n in range(1, appcore.MAX_SLOTS + 1):
            if n != self.slot and appcore.running(n):
                self.toast(f"Похоже, аккаунт {n} уже фармит (status.json). Два бота могут мешать друг другу.")
                break
        args = appcore.build_args(appcore.load_settings(self.slot), self.slot)
        try:
            self.bot.start(self.slot, args)
        except OSError as e:
            self.toast(f"Не смог запустить бота: {e}")
            return
        self.s["run_args"] = args
        try:
            appcore.save_settings(self.slot, autorun=True, run_args=args)
        except OSError:
            pass
        self.toast("Бот запущен" + (f" (аккаунт {self.slot})" if self.slot > 1 else ""))

    def stop_bot(self):
        self.bot.stop(self.slot)
        self.toast("Остановка: бот закончит данж (если внутри) и выйдет")

    def kill_bot(self):
        if not self.alive():
            self.toast("Бот не запущен")
            return
        self.bot.kill()
        self.bot.kill_remote(self.slot)
        appcore.mark_stopped(self.slot, "прерван")
        self.toast("Процесс прерван")

    def summary_toggle(self, n):
        if n != self.slot:
            if self.alive(n):
                appcore.stop(n)
                self.toast(f"Остановка аккаунта {n}")
            else:
                self.switch_slot(n)
                self.show_tab("Фарм")
                self.toast(f"Аккаунт {n}: проверьте настройки и нажмите СТАРТ")
            return
        self.toggle_run()

    # ---- аккаунт ----
    def save_account(self):
        login = self.login_input.text.strip()
        password = self.pass_input.text
        if not login:
            self.toast("Введите почту")
            return
        try:
            appcore.remember(login, password or None)
        except Exception as e:                     # noqa: BLE001
            self.toast(f"Не смог сохранить: {e}")
            return
        self.pass_input.text = ""
        self.save(login=login)
        self._chars_for = None
        self._reload_chars(force=True)
        self._paint_chips()
        self._account_note()
        self.toast("Вход сохранён" if password else "Логин сохранён (пароль остался прежним)")

    def forget_account(self):
        login = self.login_input.text.strip() or str((self.s or {}).get("login") or "")
        if not login:
            self.toast("Сначала укажите почту")
            return
        appcore.forget(login)
        self._account_note()
        self.toast(f"Пароль для {appcore.mask_login(login)} забыт")

    def _account_note(self):
        login = str((self.s or {}).get("login") or "").strip()
        if not login:
            self.acc_note.text = "Почта не задана."
            return
        parts = [f"Почта: {appcore.mask_login(login)}"]
        parts.append("пароль сохранён" if appcore.has_password(login) else "пароля нет")
        if appcore.token_alive(self.slot):
            parts.append("токен входа жив - можно без сайта")
        self.acc_note.text = "  ·  ".join(parts)

    def _refresh_accounts_list(self):
        logins = appcore.logins()
        key = tuple(logins)
        if key == self._acc_key:
            return
        self._acc_key = key
        self.acc_box.clear_widgets()
        if not logins:
            self.acc_box.add_widget(Wrap(text="Пока никто не сохранён.", color=rgba(C["muted"]),
                                         font_size=sp(11)))
            return
        for login in logins:
            btn = Flat(text=login, height=dp(32), radius=7, font_size=sp(11), bold=False)
            btn.bind(on_release=lambda _w, lg=login: self._pick_account(lg))
            self.acc_box.add_widget(btn)

    def _pick_account(self, login):
        self.login_input.text = login
        self.pass_input.text = ""
        self.save(login=login)
        self._chars_for = None
        self._reload_chars(force=True)
        self._paint_chips()
        self._account_note()

    # ---- всплывающее сообщение ----
    def toast(self, text):
        box = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))
        box.add_widget(Wrap(text=str(text), font_size=sp(13), color=rgba(C["text"])))
        ok = Flat(text="Понятно", bg=C["accent"], fg=C["on_accent"], height=dp(38))
        box.add_widget(ok)
        popup = Popup(title="Overkings", content=box, size_hint=(0.86, 0.32),
                      separator_color=rgba(C["accent"]))
        ok.bind(on_release=lambda *_a: popup.dismiss())
        popup.open()
        return popup

    # ---- обновление экрана ----
    def tick(self, _dt):
        now = time.time()
        st = appcore.status(self.slot)
        alive = self.alive()
        self.run_btn.text = "СТОП" if alive else "СТАРТ"
        self._update_banner()
        try:
            if self.tab == "Сводка":
                self._refresh_summary(now)
            elif self.tab == "Фарм":
                self._refresh_farm(st, now)
            elif self.tab == "Бой":
                self._refresh_fight(st)
            elif self.tab == "Герой":
                self._refresh_hero(st)
            elif self.tab == "Локации":
                self._refresh_places(st)
            elif self.tab == "Аккаунт":
                self._refresh_account()
        except Exception as e:                     # noqa: BLE001 - окно не должно падать от данных бота
            print("tick:", e)

    def _update_banner(self):
        cap_slot = None
        for n in (self.slot,) + tuple(k for k in range(1, appcore.MAX_SLOTS + 1) if k != self.slot):
            if appcore.status(n).get("captcha"):
                cap_slot = n
                break
        self._cap_slot = cap_slot
        if cap_slot:
            self.banner.height = dp(48)
            self.cap_btn.height = dp(40)
            self.cap_btn.disabled = False
            self.cap_btn.text = f"КАПЧА · аккаунт {cap_slot} - нажмите, чтобы ввести ответ"
        else:
            # высота 0 у полосы мало: Kivy не обрезает дочерние виджеты, кнопка рисовалась бы поверх
            # разделов. Убираем и её саму (нулевая высота + disabled), тогда рисовать нечего.
            self.banner.height = 0
            self.cap_btn.height = 0
            self.cap_btn.disabled = True
            self.cap_btn.text = ""

    def _refresh_summary(self, now):
        for n, (who, pill, lines, run) in self.sum_rows.items():
            st = appcore.status(n) if n != self.slot else appcore.status(self.slot)
            s = appcore.load_settings(n) if n != self.slot else (self.s or {})
            login = str((s.get("login") if n != self.slot else self.s.get("login")) or "")
            char = st.get("char") or s.get("char") or ""
            hero = st.get("hero") or {}
            extra = (f", ур. {hero['level']}" if hero.get("level") is not None else "")
            if hero.get("money") is not None:
                extra += f"  ·  {appcore.fmt_money(hero['money'])}"
            who.text = (appcore.mask_login(login) if login else "почта не задана") + \
                       (f"  ·  {char}" if char else "") + extra + ("  ·  в окне" if n == self.slot else "")
            alive = self.alive(n)
            if not alive:
                pill.text, pill.color = "•  ОСТАНОВЛЕН", rgba(C["muted"])
            elif st.get("captcha"):
                pill.text, pill.color = "•  ЖДЁТ КАПЧУ", rgba(C["danger"])
            elif st.get("stopping"):
                pill.text, pill.color = "•  ОСТАНОВКА", rgba(C["warn"])
            elif (st.get("wait_until") or 0) > now:
                pill.text, pill.color = f"•  ЖДЁТ {appcore.fmt_secs(st['wait_until'] - now)}", rgba(C["warn"])
            else:
                pill.text, pill.color = "•  РАБОТАЕТ", rgba(C["good"])
            run.text = "Стоп" if alive else "Старт"
            if alive:
                w = st.get("world") or {}
                where = st.get("phase") or appcore.NONE
                if w.get("region"):
                    where += f"  ·  {w['region']}" + (f", {w['map_name']}" if w.get("map_name") else "") + \
                             f" (карта {w.get('map', appcore.NONE)})"
                prog = st.get("region_progress") or {}
                if prog.get("total") and prog.get("map") == w.get("map"):
                    where += f"  ·  пройдено {appcore.region_percent(prog)}%"
                started = st.get("started")
                if started:
                    where += f"  ·  работает {appcore.fmt_duration(now - started)}"
                lines[0].text = where
                bt = st.get("battle")
                if bt:
                    hp, mhp = bt.get("hp"), bt.get("mhp")
                    lines[1].text = (f"Бой: здоровье {hp}/{mhp}  ·  комнат {bt.get('rooms', 0)}"
                                     if mhp else f"Бой: комнат {bt.get('rooms', 0)}")
                else:
                    lines[1].text = f"Данжей за запуск: {st.get('runs') or 0}"
                last = appcore.mask_text(st.get("last_log") or "")
                lines[2].text = ("Последнее: " + last[-160:]) if last else ""
            else:
                phase = st.get("phase")
                lines[0].text = f"Последнее: {phase}" if phase else "Бот не запускался"
                lines[1].text = ""
                last = appcore.mask_text(st.get("last_log") or "")
                lines[2].text = ("Последнее в журнале: " + last[-160:]) if last else ""

    def _refresh_farm(self, st, now):
        w = st.get("world") or {}
        hero = st.get("hero") or {}
        state = st.get("phase") or ("бот не запускался" if not self.alive() else appcore.NONE)
        if w.get("region"):
            state += f"  ·  {w['region']}" + (f", {w['map_name']}" if w.get("map_name") else "")
            turns = w.get("turns")
            if turns:
                state += (f"  ·  ходы {appcore.fmt_num(turns[0])}/{appcore.fmt_num(turns[1])}")
        self.farm_state[0].text = state
        if hero:
            self.farm_state[1].text = (f"{hero.get('name') or ''}  ·  уровень {hero.get('level')}  ·  "
                                       f"{appcore.fmt_money(hero.get('money'))}"
                                       + (f"  ·  HP {hero['hp']}/{hero['max_hp']}"
                                          if hero.get("max_hp") else ""))
        else:
            self.farm_state[1].text = ""
        bag = st.get("bag") or {}
        if bag:
            self.farm_state[2].text = f"Сумка: свободно {bag.get('free')} из {bag.get('capacity')}"
        else:
            self.farm_state[2].text = ""
        if now - self._stats_at >= 3.0:
            self._stats_at = now
            lines = appcore.stats_lines(self.slot)
            for i, lab in enumerate(self.stats_labels):
                lab.text = lines[i] if i < len(lines) else ("Статистика появится после первого "
                                                            "запуска бота." if i == 0 else "")
        text = ""
        if self.view_name == "Журнал":
            text = tail_lines(appcore.log_tail(self.slot))
        elif self.view_name == "Добыча за сессию":
            data = st.get("loot") or {}
            rows = [r for r in (data.get("items") or []) if isinstance(r, list) and len(r) >= 3]
            head = f"Монеты: {appcore.fmt_money(data.get('money') or 0)}   ·   видов {data.get('kinds') or len(rows)}"
            body = [f"{r[1]}  ×  {r[2]}" for r in rows]
            text = "\n".join([head, ""] + (body or ["пока ничего не подобрано"]))
        else:
            bag = st.get("bag") or {}
            rows = bag.get("items") or []
            head = f"Свободно {bag.get('free')} из {bag.get('capacity')}"
            body = [f"{r[1]}  ×  {r[2]}" for r in rows if isinstance(r, list) and len(r) >= 3]
            text = "\n".join([head, ""] + (body or ["сумка пуста"]))
        text = tail_lines(text, 22)
        if text != self.view_label.text:
            self.view_label.text = text

    def _refresh_fight(self, st):
        bt = st.get("battle")
        if not bt:
            self.fight_state[0].text = "Боя сейчас нет."
            for lab in self.fight_state[1:]:
                lab.text = ""
            return
        hp, mhp = bt.get("hp"), bt.get("mhp")
        self.fight_state[0].text = (f"Здоровье {hp}/{mhp}" if mhp else "Бой идёт") + \
            f"  ·  комнат {bt.get('rooms', 0)}  ·  убито {bt.get('kills', 0)}"
        foes = bt.get("enemies") or []
        self.fight_state[1].text = "Враги: " + (", ".join(
            f"{f.get('name')} {f.get('hp')}/{f.get('mhp')}" for f in foes[:4]) or "не видно")
        casts = bt.get("casts") or []
        self.fight_state[2].text = "Умения: " + (", ".join(f"{name} ×{n}" for name, n in casts[:5]) or "-")
        self.fight_state[3].text = (f"Сигил применён {bt.get('sigil_used')} раз" if bt.get("sigil_used")
                                    else "")

    def _refresh_hero(self, st):
        h = st.get("hero") or {}
        if not h:
            self.hero_labels[0].text = "Данных пока нет - они появятся после входа бота в мир."
            for lab in self.hero_labels[1:]:
                lab.text = ""
            return
        self.hero_labels[0].text = (f"{h.get('name') or ''}  ·  уровень {h.get('level')}"
                                    + (f"  ·  {appcore.fmt_money(h.get('money'))}"
                                       if h.get("money") is not None else ""))
        self.hero_labels[1].text = (f"Смертей: {'да' if h.get('dead') else 'нет'}  ·  "
                                    f"подъёмов уровня {h.get('level_ups', 0)}  ·  "
                                    f"опыт за запуск +{h.get('exp_gained', 0)}")
        self.hero_labels[2].text = (f"Здоровье {h.get('hp')}/{h.get('max_hp')}"
                                    if h.get("max_hp") and h.get("hp") is not None else "")
        premium = h.get("premium_until") or 0
        self.hero_labels[3].text = ("Премиум до " + time.strftime("%d.%m.%Y", time.localtime(premium))
                                    if premium else "")

    def _refresh_places(self, st):
        w = st.get("world") or {}
        prog = st.get("region_progress") or {}
        if w.get("region"):
            self.place_title.text = f"{w['region']}" + (f"  ·  {w['map_name']}" if w.get("map_name") else "") + \
                                    f"  ·  карта {w.get('map', appcore.NONE)}"
        else:
            self.place_title.text = "Бот ещё не был в мире."
        percent = appcore.region_percent(prog)
        self.progress_caption.text = (f"Регион пройден на {percent}%  ·  {prog.get('done', 0)} из "
                                      f"{prog.get('total', 0)}") if prog.get("total") else ""
        self._pg_percent = percent
        self._pg_place()
        self.place_lines[0].text = (f"Узел {w.get('node')}  ·  рядом юнитов {w.get('nearby')}  ·  "
                                    f"предметов {w.get('items')}" if w.get("node") else "")
        self.place_lines[1].text = (f"Опасность: {'да' if w.get('danger') else 'нет'}"
                                    if w else "")
        self.place_lines[2].text = (f"Ходы {appcore.fmt_num(w['turns'][0])} из {appcore.fmt_num(w['turns'][1])}"
                                    if w.get("turns") else "")
        regions = appcore.regions_selected(self.s or {})
        self.route_text.text = ("  >  ".join(appcore.REGION_NAMES[n] for n in regions)
                                if regions else "Маршрут пуст: бот работает в текущем регионе.")

    def _pg_place(self, *_):
        box = getattr(self, "_pg_box", None)
        if box is None:
            return
        self._pg_bg_rect.pos = (box.x, box.y)
        self._pg_bg_rect.size = box.size
        percent = max(0, min(100, int(getattr(self, "_pg_percent", 0))))
        self._pg_fill_rect.pos = (box.x, box.y)
        self._pg_fill_rect.size = (box.width * percent / 100.0, box.height)

    def _refresh_account(self):
        self._account_note()
        self._refresh_accounts_list()


if __name__ == "__main__":
    OverkingsApp().run()
