"""Окно Overkings для Android (Kivy): те же 7 разделов, что у panel.py на ПК, и те же файлы бота.

Запуск бота - дочерним процессом (botproc.py), общение только через файлы:
status.json, stop.flag, captcha_answer.txt, probe_log.txt. Поэтому окно можно закрыть, а бот
продолжит работать - при следующем запуске окно увидит его по status.json.

Сборка: buildozer android debug (см. README-apk.txt). Исходники бота в эту папку кладёт sync_bot.py.
"""
import os
import threading
import time

from kivy.config import Config

Config.set("graphics", "width", "430")
Config.set("graphics", "height", "900")

from kivy.app import App                                    # noqa: E402
from kivy.clock import Clock                                # noqa: E402
from kivy.core.text import Label as CoreLabel               # noqa: E402
from kivy.core.window import Window                         # noqa: E402
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle  # noqa: E402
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
from kivy.uix.widget import Widget                          # noqa: E402

import appcore                                              # noqa: E402
import botproc                                              # noqa: E402
from ovk import inventory, logclean, notify, supervisor, token_keep   # noqa: E402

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


class Bar(Widget):
    """Полоса прогресса (опыт героя и т. п.)."""

    def __init__(self, color=None, bg=None, radius=4, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(10))
        super().__init__(**kw)
        self._frac = 0.0
        with self.canvas:
            self._bg_color = Color(*rgba(bg or C["field"]))
            self._bg_rect = RoundedRectangle(radius=[dp(radius)])
            self._fg_color = Color(*rgba(color or C["accent"]))
            self._fg_rect = RoundedRectangle(radius=[dp(radius)])
        self.bind(pos=self._place, size=self._place)

    def set(self, frac):
        try:
            frac = float(frac)
        except (TypeError, ValueError):
            frac = 0.0
        self._frac = max(0.0, min(1.0, frac))
        self._place()

    def _place(self, *_):
        self._bg_rect.pos = (self.x, self.y)
        self._bg_rect.size = self.size
        self._fg_rect.pos = (self.x, self.y)
        self._fg_rect.size = (self.width * self._frac, self.height)


class Tile(BoxLayout):
    """Плитка «В цифрах»: подпись сверху, значение снизу (высота растёт, если значение в 2 строки)."""

    def __init__(self, title="", **kw):
        kw.setdefault("orientation", "vertical")
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", dp(48))
        kw.setdefault("padding", (dp(4), dp(4), dp(4), dp(4)))
        kw.setdefault("spacing", dp(1))
        super().__init__(**kw)
        with self.canvas.before:
            self._color = Color(*rgba(C["field"]))
            self._rect = RoundedRectangle(radius=[dp(6)])
        self.bind(pos=self._place, size=self._place)
        head = Label(text=title, color=rgba(C["muted"]), font_size=sp(10),
                     size_hint_y=None, height=dp(14), halign="center", valign="middle")
        head.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
        self.add_widget(head)
        self.val = Wrap(text=appcore.NONE, color=rgba(C["text"]), font_size=sp(10), bold=True,
                        halign="center", valign="middle")
        self.val.bind(height=self._val_height)
        self.add_widget(self.val)
        self._val_height()

    def _val_height(self, *_):
        self.height = dp(24) + self.val.height

    def set(self, text, color=None):
        self.val.text = str(text)
        self.val.color = rgba(color or C["text"])

    def _place(self, *_):
        self._rect.pos = (self.x, self.y)
        self._rect.size = self.size


class FieldView(Widget):
    """Схема поля боя (как «Схема» в «Картинке боя» на ПК): камни, юниты, здоровье, цель."""

    HALF = 1100          # сколько пикселей поля боя видно по обе стороны от персонажа
    MINI_H = 46

    def __init__(self, **kw):
        super().__init__(**kw)
        self._tex = []

    def _text(self, x, y, s, color, size=9, anchor="center", bold=False):
        lab = CoreLabel(text=str(s), font_size=max(1, int(sp(size))), color=rgba(color), bold=bold)
        lab.refresh()
        tw, th = lab.texture.size
        if anchor == "center":
            x, y = x - tw / 2.0, y - th / 2.0
        elif anchor == "w":
            y = y - th / 2.0
        elif anchor == "e":
            x, y = x - tw, y - th / 2.0
        self._tex.append(lab)
        Color(*rgba(color))
        Rectangle(texture=lab.texture, pos=(x, y), size=(tw, th))

    def _hp_bar(self, x, y, hp, mhp, width):
        if not mhp or hp is None:
            return
        frac = max(0.0, min(1.0, float(hp) / float(mhp)))
        color = C["good"] if frac > 0.6 else C["warn"] if frac > 0.3 else C["danger"]
        Color(*rgba("#2a2f39"))
        Rectangle(pos=(x - width / 2.0, y - dp(2)), size=(width, dp(4)))
        Color(*rgba(color))
        Rectangle(pos=(x - width / 2.0, y - dp(2)), size=(width * frac, dp(4)))

    def draw_msg(self, msg):
        w, h = max(self.width, dp(200)), max(self.height, dp(150))
        self._text(w / 2.0, h / 2.0, msg, C["muted"], 12)

    def draw(self, st):
        """Нарисовать status.json. True - нарисовано поле боя, False - текстовое сообщение."""
        cv = self.canvas
        cv.clear()
        self._tex = []
        w, h = max(self.width, dp(200)), max(self.height, dp(150))
        Color(*rgba("#14171d"))
        Rectangle(pos=self.pos, size=self.size)
        now = time.time()
        try:
            updated = float(st.get("updated") or 0)
        except (TypeError, ValueError):
            updated = 0.0
        f = st.get("field")
        if not f or not isinstance(f, dict) or not f.get("me") or now - updated >= 5:
            world = st.get("world") or {}
            recent = now - updated < 300      # в мире бот пишет статус реже, чем в бою
            if recent and st.get("running") and world.get("map") is not None:
                msg = ("Бот в мире: " + (f"{world.get('map_name')} · " if world.get("map_name") else "")
                       + f"карта {world.get('map')} · узел {world.get('node', appcore.NONE)}")
                if world.get("region"):
                    msg += f"\n{world['region']}"
                self.draw_msg(msg)
            else:
                self.draw_msg("Бот не на поле боя - картинка появится, когда он войдёт в данж."
                              if st.get("running") else "Бот не запущен.")
            return False
        me = f["me"]
        units = f.get("units") or []
        stones = f.get("stones") or []
        mh = dp(self.MINI_H)
        self._draw_mini(f, me, units, stones, w, h, mh)
        top, bottom = h - mh - dp(34), dp(28)
        half = float(self.HALF)
        x0 = me["x"] - half
        sx = w / (2.0 * half)
        seen = [u for u in units if abs(u["x"] - me["x"]) <= half * 1.1]
        ys = [me["y"]] + [u["y"] for u in seen] + [s.get("y") if s.get("y") is not None else me["y"]
                                                     for s in stones]
        y_lo, y_hi = min(ys) - 120, max(ys) + 120
        if y_hi - y_lo < 500:
            mid = (y_hi + y_lo) / 2.0
            y_lo, y_hi = mid - 250, mid + 250
        sy = max(0.0001, (bottom - top) / float(y_hi - y_lo))

        def px(x, y):
            return (x - x0) * sx, bottom + (y - y_lo) * sy

        Color(*rgba("#14171d"))
        Rectangle(pos=(0, bottom), size=(w, top - bottom))
        for edge in (-900, 900):
            ex, _ = px(me["x"] + edge, me["y"])
            Color(*rgba("#2a303b"))
            Line(points=[ex, bottom, ex, top], width=1)
        for s in stones:
            sx_ = s.get("x") or 0
            if abs(sx_ - me["x"]) > half * 1.2:
                continue
            x, y = px(sx_, s.get("y") if s.get("y") is not None else me["y"])
            role = s.get("role")
            color = {4: C["danger"], 5: C["accent"]}.get(role, "#6b7280")
            if s.get("used"):
                color = "#4b5563"
            label = {4: "выход", 5: "переход"}.get(role, "вход")
            outline = C["warn"] if f.get("touch") == s.get("id") else color
            Color(*rgba(color))
            Rectangle(pos=(x - dp(7), y - dp(10)), size=(dp(14), dp(32)))
            Color(*rgba(outline))
            Line(rectangle=(x - dp(7), y - dp(10), dp(14), dp(32)), width=dp(2))
            self._text(x, y - dp(20), label, color, 8)
        for u in seen:
            x, y = px(u["x"], u["y"])
            if not u.get("alive"):
                self._text(x, y, "✕", "#4b5563", 9)
                continue
            ally = u.get("rel") == 2
            color = "#5eead4" if ally else C["danger"] if u.get("rel") == 0 else C["warn"]
            r = dp(7 if ally else 8)
            if u.get("target"):
                Color(*rgba(C["warn"]))
                Line(circle=(x, y, r + dp(7)), width=dp(2))
            Color(*rgba(color))
            Ellipse(pos=(x - r, y - r), size=(2 * r, 2 * r))
            self._hp_bar(x, y + dp(16), u.get("hp"), u.get("mhp"), dp(34))
            self._text(x, y - dp(16), str(u.get("name") or "")[:18], color if ally else "#d1d5db", 8)
        x, y = px(me["x"], me["y"])
        Color(*rgba("#ffffff"))
        Ellipse(pos=(x - dp(12), y - dp(12)), size=(dp(24), dp(24)))
        Color(*rgba(C["good"]))
        Ellipse(pos=(x - dp(10), y - dp(10)), size=(dp(20), dp(20)))
        self._hp_bar(x, y + dp(22), me.get("hp"), me.get("mhp"), dp(50))
        self._text(x, y - dp(20), "я", C["good"], 9, bold=True)
        self._text(dp(10), h - mh - dp(12), battle_info_line(st, f), C["text"], 10, anchor="w", bold=True)
        legend = [(C["good"], "я"), (C["danger"], "враг"), ("#5eead4", "союзник"), (C["warn"], "цель"),
                  (C["accent"], "переход"), (C["danger"], "выход")]
        lx = dp(10)
        for color, text in legend:
            Color(*rgba(color))
            Ellipse(pos=(lx, dp(8)), size=(dp(9), dp(9)))
            self._text(lx + dp(13), dp(12), text, C["muted"], 8, anchor="w")
            lx += dp(26) + dp(7) * len(text)
        return True

    def _draw_mini(self, f, me, units, stones, w, h, mh):
        """Весь данж полоской: где камни, где я, где враги; рамка - что видно на картинке."""
        Color(*rgba("#1b1f27"))
        Rectangle(pos=(0, h - mh), size=(w, mh))
        xs = [me["x"]] + [u["x"] for u in units] + [s.get("x") or 0 for s in stones]
        lo, hi = min(xs) - 200, max(xs) + 200
        k = (w - dp(20)) / max(1.0, hi - lo)
        y = h - mh / 2.0 - dp(4)
        self._text(dp(10), h - dp(9), "весь данж", C["muted"], 8, anchor="w")
        Color(*rgba("#2a303b"))
        Line(points=[dp(10), y, w - dp(10), y], width=dp(3))
        half = float(self.HALF)
        vx0 = dp(10) + (me["x"] - half - lo) * k
        vx1 = dp(10) + (me["x"] + half - lo) * k
        Color(*rgba("#5b6478"))
        Line(rectangle=(min(vx0, vx1), y - dp(12), abs(vx1 - vx0), dp(24)), width=1)
        for s in stones:
            sx = dp(10) + ((s.get("x") or 0) - lo) * k
            color = "#4b5563" if s.get("used") else {4: C["danger"], 5: C["accent"]}.get(s.get("role"), "#6b7280")
            Color(*rgba(color))
            Rectangle(pos=(sx - dp(3), y - dp(9)), size=(dp(6), dp(18)))
        for u in units:
            if not u.get("alive"):
                continue
            ux = dp(10) + (u["x"] - lo) * k
            color = "#5eead4" if u.get("rel") == 2 else C["danger"] if u.get("rel") == 0 else C["warn"]
            Color(*rgba(color))
            Ellipse(pos=(ux - dp(2), y - dp(2)), size=(dp(4), dp(4)))
        mx = dp(10) + (me["x"] - lo) * k
        Color(*rgba("#ffffff"))
        Ellipse(pos=(mx - dp(6), y - dp(6)), size=(dp(12), dp(12)))
        Color(*rgba(C["good"]))
        Ellipse(pos=(mx - dp(4.5), y - dp(4.5)), size=(dp(9), dp(9)))


def battle_info_line(st, f):
    b = st.get("battle") or {}
    names = {"fight": "сражается", "walk": "идёт к камню", "touch": "касается камня", "exited": "вышел",
             "dead": "погиб", "failed": "сдался"}
    return (f"{names.get(f.get('state'), f.get('state'))}{' · в бою' if f.get('war') else ''} · "
            f"убито {b.get('kills', 0)} · комната {b.get('rooms', 0) + 1} · x={f['me']['x']}")


class BattlePopup(Popup):
    """«Картинка боя»: пока открыта, view.flag просит бота класть поле боя в status.json."""

    REFRESH = 0.25

    def __init__(self, app, slot):
        self.app = app
        self.slot = int(slot)
        self._ev = None
        box = BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(6))
        self.field = FieldView()
        box.add_widget(self.field)
        close = Flat(text="Закрыть", height=dp(38))
        box.add_widget(close)
        super().__init__(title=f"Картинка боя · аккаунт {self.slot}", content=box,
                         size_hint=(0.97, 0.9), separator_color=rgba(C["accent"]))
        close.bind(on_release=lambda *_a: self.dismiss())
        self.bind(on_dismiss=self._closed)

    def open(self, *_a):
        appcore.set_view_flag(self.slot, True)
        super().open(*_a)
        self._ev = Clock.schedule_interval(self._tick, self.REFRESH)
        self._tick(0)

    def _tick(self, _dt):
        st = appcore.status(self.slot)
        self.field.draw(st)

    def _closed(self, *_a):
        if self._ev is not None:
            try:
                Clock.unschedule(self._ev)
            except Exception:                      # noqa: BLE001
                pass
            self._ev = None
        try:
            appcore.set_view_flag(self.slot, False)
        except Exception:                          # noqa: BLE001
            pass
        if getattr(self.app, "battle_popup", None) is self:
            self.app.battle_popup = None


class ItemsPopup:
    """«Настроить предметы…»: вещи из items_seen.json, правило Авто / Продавать / В банк / Не трогать.
    Сохраняется сразу в настройки (item_rules), как ItemsWindow на ПК."""

    SHOW_MAX = 150

    def __init__(self, app, slot):
        self.app = app
        self.slot = int(slot)
        self.seen = appcore.items_seen()
        s = app.s if (app.slot == self.slot and app.s) else appcore.load_settings(self.slot)
        self.rules = inventory.clean_rules(s.get("item_rules"))
        label_of = inventory.RULE_LABELS
        self.by_label = {label_of[r]: r for r in inventory.RULES}
        self.labels = [label_of["auto"]] + [label_of[r] for r in inventory.RULES]
        self._rendering = False
        self._render_ev = None
        self._closed_ev = None
        box = BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(8))
        top = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(40), spacing=dp(6))
        self.query = Field(hint_text="поиск по имени")
        self.query.bind(text=lambda *_a: self._render_later())
        cats = ["Все разделы", "Со своим правилом"] + [ru for _, ru in inventory.CATEGORIES]
        self.cat = Pick(text=cats[0], values=cats)
        self.cat.size_hint_x = None
        self.cat.width = dp(150)
        self.cat.bind(text=lambda *_a: self.render())
        top.add_widget(self.query)
        top.add_widget(self.cat)
        box.add_widget(top)
        self.note = Wrap(text="", color=rgba(C["muted"]), font_size=sp(11))
        box.add_widget(self.note)
        self.list_box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=dp(3))
        self.list_box.bind(minimum_height=self.list_box.setter("height"))
        scroll = ScrollView(bar_width=dp(3), do_scroll_x=False)
        scroll.add_widget(self.list_box)
        box.add_widget(scroll)
        close = Flat(text="Готово", bg=C["accent"], fg=C["on_accent"], height=dp(38))
        box.add_widget(close)
        self.popup = Popup(title="Предметы: продать или в банк", content=box, size_hint=(0.96, 0.9),
                           separator_color=rgba(C["accent"]))
        close.bind(on_release=lambda *_a: self.popup.dismiss())
        self.popup.bind(on_dismiss=self._closed)

    def open(self):
        self.popup.open()
        self.render()

    def _closed(self, *_a):
        if self._render_ev is not None:
            try:
                Clock.unschedule(self._render_ev)
            except Exception:                      # noqa: BLE001
                pass
            self._render_ev = None
        if getattr(self.app, "items_popup", None) is self:
            self.app.items_popup = None

    def _render_later(self):
        if self._render_ev is not None:
            try:
                Clock.unschedule(self._render_ev)
            except Exception:                      # noqa: BLE001
                pass
        self._render_ev = Clock.schedule_once(lambda _dt: self.render(), 0.25)

    def matches(self):
        q = self.query.text.strip().casefold()
        cat = self.cat.text
        ru_to_key = {ru: key for key, ru in inventory.CATEGORIES}
        out = []
        for name, rec in self.seen.items():
            rec = rec if isinstance(rec, dict) else {}
            if q and q not in str(name).casefold():
                continue
            if cat == "Со своим правилом" and name not in self.rules:
                continue
            if cat in ru_to_key and rec.get("cat") != ru_to_key[cat]:
                continue
            out.append(name)
        return sorted(out, key=lambda n: (n not in self.rules, str.casefold(n)))

    def render(self):
        self._render_ev = None
        self.list_box.clear_widgets()
        names = self.matches()
        if not self.seen:
            self.note.text = "Пока пусто: список заполнится, когда бот заглянет в сумку (постфарм)."
        else:
            more = f", показаны первые {self.SHOW_MAX} - уточните поиск" if len(names) > self.SHOW_MAX else ""
            self.note.text = f"Найдено {len(names)}{more}"
        self._rendering = True
        try:
            for name in names[:self.SHOW_MAX]:
                rec = self.seen.get(name) or {}
                rec = rec if isinstance(rec, dict) else {}
                cat = inventory.CATEGORY_RU.get(rec.get("cat"), "")
                row = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(40), spacing=dp(4))
                title = str(name)
                if len(title) > 30:
                    title = title[:29] + "…"
                nm = Label(text=title, color=rgba(C["text"]), font_size=sp(11), halign="left", valign="middle",
                           size_hint_x=0.5, shorten=False)
                nm.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
                ct = Label(text=cat, color=rgba(C["muted"]), font_size=sp(10), halign="left", valign="middle",
                           size_hint_x=0.2)
                ct.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
                rule = self.rules.get(name)
                pick = Pick(text=inventory.RULE_LABELS.get(rule, self.labels[0]), values=self.labels)
                pick.size_hint_x = 0.3
                pick.height = dp(32)
                pick.font_size = sp(11)
                pick.bind(text=lambda w, v, n=name: self._rule_changed(n, v))
                row.add_widget(nm)
                row.add_widget(ct)
                row.add_widget(pick)
                self.list_box.add_widget(row)
        finally:
            self._rendering = False

    def _rule_changed(self, name, label):
        if self._rendering:
            return
        rule = self.by_label.get(label)
        if rule:
            self.rules[name] = rule
        else:
            self.rules.pop(name, None)
        self.app.save(item_rules=dict(self.rules))
        self.app.refresh_rules_note()


def tail_lines(text, count=18):
    lines = [line.rstrip() for line in str(text or "").splitlines() if line.strip()]
    return "\n".join(lines[-count:])


def group_num(value):
    """Число с пробелами между разрядами: 2871572 -> «2 871 572» (как fmt_num в panel.py)."""
    try:
        return f"{int(value):,}".replace(",", " ")
    except (TypeError, ValueError):
        return str(value)


class OverkingsApp(App):
    title = "Overkings"

    # ---- жизненный цикл ----
    def build(self):
        Window.clearcolor = rgba(C["bg"])
        Window.softinput_mode = "below_target"
        self.slot = 1
        self.s = {}
        self.tab = appcore.START_TAB
        self.bots = {n: botproc.BotProcess() for n in range(1, appcore.MAX_SLOTS + 1)}
        self.bot = self.bots[1]
        self.watch = {n: supervisor.Watch() for n in range(1, appcore.MAX_SLOTS + 1)}
        self.restart_at = {}
        self.restart_quiet = set()
        self.keepers = {}
        self.keep_retry = {}
        self.keep_next = 0.0
        self.sup_next = 0.0
        self._tidy_at = 0.0
        self.captcha_told = {}
        self.deaths = {n: notify.Deaths() for n in range(1, appcore.MAX_SLOTS + 1)}
        self._busy = False
        self._stats_at = 0.0
        self._rules_at = 0.0
        self._log_key = None
        self._cap_slot = None
        self._acc_key = None
        self._sum_at = 0.0
        self.exp_mark = {}
        self.skill_classes = {}
        self.seen_skills = {}
        self.skill_buttons = {}
        self.skill_class = None
        self.skill_char = None
        self.skill_char_at = 0.0
        self.skill_char_found = True
        self.pet_buttons = {}
        self.point_toggles = {}
        self.items_popup = None
        self.battle_popup = None
        self._bg_started = False        # foreground-служба «keeper» запущена (Android)
        self._wake = None               # запасной PARTIAL_WAKE_LOCK окна
        self._asked_notif = False
        for n in range(1, appcore.MAX_SLOTS + 1):
            try:
                appcore.set_view_flag(n, False)     # флаг от упавшего окна - бот зря считал бы картинку
            except Exception:                       # noqa: BLE001
                pass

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

    def on_stop(self):
        # окно закрывают: ботов мягко останавливаем (каждый закончит данж и выйдет сам), как panel.on_close
        for n in range(1, appcore.MAX_SLOTS + 1):
            try:
                if self._slot_alive(n):
                    appcore.stop(n)
            except Exception:                       # noqa: BLE001
                pass
            try:
                appcore.set_view_flag(n, False)
            except Exception:                       # noqa: BLE001
                pass
        self._stop_bg_service()

    def keep_awake(self):
        try:
            from jnius import autoclass
            activity = autoclass("org.kivy.android.PythonActivity").mActivity
            params = autoclass("android.view.WindowManager$LayoutParams")
            activity.getWindow().addFlags(params.FLAG_KEEP_SCREEN_ON)
            if not self._asked_notif:
                self._asked_notif = True
                try:
                    if int(autoclass("android.os.Build$VERSION").SDK_INT) >= 33:
                        perm = "android.permission.POST_NOTIFICATIONS"
                        if not activity.checkSelfPermission(perm):
                            activity.requestPermissions([perm], 101)
                except Exception:                  # noqa: BLE001
                    pass
        except Exception:          # noqa: BLE001 - на ПК jnius нет, это нормально
            pass

    # ---- фоновая работа при свёрнутом окне / заблокированном экране ----
    def _bg_activity(self):
        from jnius import autoclass
        return autoclass("org.kivy.android.PythonActivity").mActivity

    def _start_bg_service(self):
        """Android: foreground-служба «keeper» + PARTIAL_WAKE_LOCK, чтобы бот работал с погашенным экраном."""
        if not appcore.is_android():
            return
        try:
            from jnius import autoclass
            activity = self._bg_activity()
            service = autoclass("org.overkings.overkings.ServiceKeeper")
            try:
                service.start(activity, "", "Overkings", "Бот работает в фоне", "")
            except Exception:                      # noqa: BLE001 - другая перегрузка start()
                service.start(activity, "")
            self._bg_started = True
        except Exception as e:                     # noqa: BLE001
            print("service start:", e)
        if self._wake is None:
            try:
                from jnius import autoclass
                ctx = self._bg_activity().getApplicationContext()
                pm = ctx.getSystemService("power")
                wake = pm.newWakeLock(autoclass("android.os.PowerManager").PARTIAL_WAKE_LOCK,
                                      "overkings:ui")
                wake.setReferenceCounted(False)
                wake.acquire()
                self._wake = wake
            except Exception:                      # noqa: BLE001
                pass

    def _stop_bg_service(self):
        if not appcore.is_android():
            return
        try:
            wake = self._wake
            self._wake = None
            if wake is not None and wake.isHeld():
                wake.release()
        except Exception:                          # noqa: BLE001
            pass
        try:
            from jnius import autoclass
            service = autoclass("org.overkings.overkings.ServiceKeeper")
            service.stop(self._bg_activity())
        except Exception:                          # noqa: BLE001
            pass
        self._bg_started = False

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

    def _toggle(self, parent, text, **kw):
        t = Toggle(text=text, **kw)
        parent.add_widget(t)
        return t

    def tab_summary(self, box):
        self.sum_rows = {}
        for n in range(1, appcore.MAX_SLOTS + 1):
            card = self._card(box, f"АККАУНТ {n}")
            who = self._label(card, "", size=12, bold=True)
            pill = Label(text="", halign="left", valign="middle", size_hint_y=None, height=dp(18),
                         color=rgba(C["muted"]), font_size=sp(11), bold=True)
            pill.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, None)))
            card.add_widget(pill)
            lines = [self._label(card, "", size=12 if i < 2 else 11,
                                 color=C["text"] if i < 3 else C["muted"]) for i in range(4)]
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
        c = self._card(box, "НАВЫКИ")
        tools = self._row(c, dp(34))
        self.skill_spinner = Pick(text="", values=[""], size_hint_x=0.56)
        self.skill_spinner.bind(text=lambda *_a: self._skill_class_changed())
        tools.add_widget(self.skill_spinner)
        for text, width, cmd in (("Все", dp(42), lambda: self.set_all_skills(True)),
                                 ("Снять", dp(50), lambda: self.set_all_skills(False)),
                                 ("↻", dp(32), lambda: self.reload_skills())):
            btn = Flat(text=text, height=dp(30), radius=7, font_size=sp(11),
                       size_hint_x=None, width=width)
            btn.bind(on_release=lambda *_a, fn=cmd: fn())
            tools.add_widget(btn)
        self.skill_count = Label(text="", color=rgba(C["text"]), bold=True, font_size=sp(10),
                                 size_hint_x=0.2, halign="center", valign="middle")
        self.skill_count.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
        tools.add_widget(self.skill_count)
        self.skills_grid = GridLayout(cols=2, size_hint_y=None, spacing=dp(4))
        self.skills_grid.bind(minimum_height=self.skills_grid.setter("height"))
        c.add_widget(self.skills_grid)

        # «Герои дриады» - в отдельной ячейке, чтобы карточку можно было убрать/вернуть (только у дриады)
        self.pets_slot = BoxLayout(orientation="vertical", size_hint_y=None, height=0)
        self.pets_slot.bind(minimum_height=self.pets_slot.setter("height"))
        box.add_widget(self.pets_slot)
        c = Card("ГЕРОИ ДРИАДЫ")
        self.pets_card = c
        first_opts = list(appcore.PET_FIRST) + [(0, "Любой")]
        second_opts = [(appcore.PET_WOLVES, "Волки"), (-1, "Не звать")]
        for title, options in (("Первый герой", first_opts), ("Второй герой", second_opts)):
            c.add_widget(self._plain(title, color=rgba(C["accent"]), bold=True, font_size=sp(11),
                                     size_hint_y=None, height=dp(18)))
            grid = GridLayout(cols=len(options), size_hint_y=None, spacing=dp(4))
            grid.bind(minimum_height=grid.setter("height"))
            for sid, label in options:
                btn = Flat(text=label, height=dp(38), radius=8, font_size=sp(11))
                btn.bind(on_release=lambda _w, t=title, s=sid: self.pick_pet(t, s))
                grid.add_widget(btn)
                self.pet_buttons[(title, sid)] = btn
            c.add_widget(grid)

        c = self._card(box, "КАРТИНКА БОЯ")
        self._label(c, "Схема поля боя: камни, враги, здоровье, цель. Картинка обновляется, пока окно "
                       "открыто.", color=C["muted"], size=11)
        open_btn = Flat(text="Открыть картинку боя", height=dp(36), radius=8)
        open_btn.bind(on_release=lambda _w: self.open_battle_view())
        c.add_widget(open_btn)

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
        top = self._row(c, dp(24))
        self.h_level = Label(text="Уровень —", color=rgba(C["accent"]), bold=True, font_size=sp(14),
                             size_hint_x=None, width=dp(96), halign="left", valign="middle")
        self.h_level.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
        top.add_widget(self.h_level)
        self.h_exp_bar = Bar(color=C["accent"], height=dp(10))
        top.add_widget(self.h_exp_bar)
        self.h_exp = Label(text="", color=rgba(C["muted"]), font_size=sp(10), size_hint_x=0.42,
                           halign="right", valign="middle")
        self.h_exp.bind(size=lambda w, _v: setattr(w, "text_size", (w.width, w.height)))
        top.add_widget(self.h_exp)
        tiles = GridLayout(cols=4, size_hint_y=None, spacing=dp(4))
        tiles.bind(minimum_height=tiles.setter("height"))
        self.h_tiles = {}
        for key, title in (("hp", "Здоровье"), ("money", "Золото"), ("bank", "В банке"),
                           ("platinum", "Платина")):
            tile = Tile(title)
            tiles.add_widget(tile)
            self.h_tiles[key] = tile
        c.add_widget(tiles)
        self.h_note = self._label(c, "", color=C["muted"], size=11)

        self.sigil_toggle = self._toggle(c, "Призывать сигил (собирает добычу)", height=dp(36))
        self.sigil_toggle.bind(on_release=lambda *_a: self._sigil_changed())
        self.loot_toggle = self._toggle(c, "Собирать дроп вручную перед выходом", height=dp(36))
        self.loot_toggle.bind(on_release=lambda *_a: self._loot_changed())

        c = self._card(box, "ПРОЦЕСС")
        self.proc_labels = {}
        for name in ("Процесс", "Аккаунт", "Персонаж", "Режим", "Вход"):
            self.proc_labels[name] = self._label(c, f"{name}: {appcore.NONE}", size=11)
        self.keep_toggle = self._toggle(c, "Держать вход (продлевать токен, пока бот стоит)",
                                        height=dp(36))
        self.keep_toggle.bind(on_release=lambda *_a: self._keep_changed())

        c = self._card(box, "МИР")
        self.world_labels = {}
        for name in ("Карта / узел", "Ходы", "Движение", "Рядом / сумка"):
            self.world_labels[name] = self._label(c, f"{name}: {appcore.NONE}", size=11)

    def tab_places(self, box):
        c = self._card(box, "ЧТО ФАРМИТЬ")
        self.point_toggles = {}
        for code, ru in appcore.DUNGEON_MODES:
            t = Toggle(text=ru, group="point", allow_no_selection=False, height=dp(36))
            t.bind(on_release=lambda *_a: self._point_changed())
            c.add_widget(t)
            self.point_toggles[code] = t

        c = self._card(box, "НЕ ФАРМИТЬ ЛОКАЦИИ")
        grid = GridLayout(cols=2, size_hint_y=None, spacing=dp(4))
        grid.bind(minimum_height=grid.setter("height"))
        self.skip_toggles = {}
        for key, text in appcore.SKIP_TOGGLES:
            t = Toggle(text=text, height=dp(34))
            t.bind(on_release=lambda *_a: self._skip_changed())
            grid.add_widget(t)
            self.skip_toggles[key] = t
        c.add_widget(grid)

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

        c = self._card(box, "БОЙ В ЛОКАЦИИ")
        self.kill_one = Toggle(text="Убивать по одному", group="killmode", allow_no_selection=False,
                               height=dp(36))
        self.kill_all = Toggle(text="Собрать всех и убить", group="killmode", allow_no_selection=False,
                               height=dp(36))
        self.kill_one.bind(on_release=lambda *_a: self._killmode_changed())
        self.kill_all.bind(on_release=lambda *_a: self._killmode_changed())
        c.add_widget(self.kill_one)
        c.add_widget(self.kill_all)
        self.zigzag_toggle = Toggle(text="Бежать зигзагом", height=dp(36))
        self.zigzag_toggle.bind(on_release=lambda *_a: self._zigzag_changed())
        c.add_widget(self.zigzag_toggle)

        c = self._card(box, "ПРЕДМЕТЫ: ПРОДАТЬ ИЛИ В БАНК")
        row = self._row(c, dp(38))
        items_btn = Flat(text="Настроить предметы…", height=dp(34), radius=7)
        items_btn.bind(on_release=lambda _w: self.open_items())
        reset_btn = Flat(text="По умолчанию", height=dp(34), radius=7)
        reset_btn.bind(on_release=lambda _w: self.reset_items())
        row.add_widget(items_btn)
        row.add_widget(reset_btn)
        self.v_rules = self._label(c, "", color=C["muted"], size=11)

    def tab_account(self, box):
        rules = appcore.rules()
        c = self._card(box, "ВХОД В АККАУНТ")
        row = self._row(c, dp(42))
        row.add_widget(self._plain("Почта", size_hint_x=None, width=dp(70)))
        self.login_input = Field(hint_text="почта от сайта игры")
        row.add_widget(self.login_input)
        row = self._row(c, dp(42))
        row.add_widget(self._plain("Пароль", size_hint_x=None, width=dp(70)))
        self.pass_input = Field(hint_text="пароль от сайта игры", password=True)
        self.pass_input.bind(on_text_validate=lambda *_a: self.save_account())
        row.add_widget(self.pass_input)
        self.pass_show = Toggle(text="Показать пароль", height=dp(32), font_size=sp(11))
        self.pass_show.bind(on_release=lambda *_a: setattr(
            self.pass_input, "password", self.pass_show.state != "down"))
        c.add_widget(self.pass_show)
        row = self._row(c, dp(38))
        save_btn = Flat(text="Сохранить вход", height=dp(34), radius=7)
        save_btn.bind(on_release=lambda _w: self.save_account())
        forget_btn = Flat(text="Забыть пароль", height=dp(34), radius=7)
        forget_btn.bind(on_release=lambda _w: self.forget_account())
        row.add_widget(save_btn)
        row.add_widget(forget_btn)
        self.acc_note = self._label(c, "", size=11, color=C["muted"])

        c = self._card(box, "БЕЗ ПРИСМОТРА")
        self.watchdog_toggle = self._toggle(c, "Перезапускать зависшего бота")
        self.watchdog_toggle.state = "down" if rules.get("watchdog", True) else "normal"
        self.watchdog_toggle.bind(on_release=lambda *_a: self._watchdog_changed())
        self._label(c, "Сторож сам перезапустит бота, если тот завис, стоит на месте или закрылся сам. "
                       "Капча, падение и много смертей придут в уведомления.", color=C["muted"], size=11)

        c = self._card(box, "УВЕДОМЛЕНИЯ В TELEGRAM")
        self.tg_on = Toggle(text="Присылать: капча, бот завис или упал, много смертей, итог дня",
                            height=dp(36), font_size=sp(11))
        self.tg_on.state = "down" if rules.get("tg_on") else "normal"
        self.tg_on.bind(on_release=lambda *_a: appcore.rules_set(tg_on=self.tg_on.state == "down"))
        c.add_widget(self.tg_on)
        row = self._row(c, dp(40))
        row.add_widget(self._plain("Токен бота", size_hint_x=None, width=dp(78), font_size=sp(11)))
        has_tok = bool(appcore.tg_token())
        self.tg_token_input = Field(hint_text="сохранён" if has_tok else "от @BotFather: 123456789:AA...",
                                    password=True, font_size=sp(12))
        row.add_widget(self.tg_token_input)
        row = self._row(c, dp(40))
        row.add_widget(self._plain("Номер чата", size_hint_x=None, width=dp(78), font_size=sp(11)))
        self.tg_chat_input = Field(hint_text="нажмите «Найти мой чат»", font_size=sp(12))
        self.tg_chat_input.text = str(rules.get("tg_chat") or "")
        row.add_widget(self.tg_chat_input)
        find_btn = Flat(text="Найти мой чат", height=dp(32), radius=7, font_size=sp(10),
                        size_hint_x=None, width=dp(104))
        find_btn.bind(on_release=lambda _w: self.tg_find_chat())
        row.add_widget(find_btn)
        row = self._row(c, dp(38))
        row.add_widget(self._plain("Итог дня в", size_hint_x=None, width=dp(78), font_size=sp(11)))
        hour = f"{int(rules.get('tg_hour', 22)):02d}:00"
        if hour not in appcore.TG_HOURS:
            hour = "22:00"
        self.tg_hour_pick = Pick(text=hour, values=appcore.TG_HOURS, size_hint_x=None, width=dp(84))
        self.tg_hour_pick.bind(text=lambda *_a: self._tg_hour_changed())
        row.add_widget(self.tg_hour_pick)
        row = self._row(c, dp(38))
        tg_save_btn = Flat(text="Сохранить", height=dp(34), radius=7)
        tg_save_btn.bind(on_release=lambda _w: self.tg_save())
        tg_test_btn = Flat(text="Проверить", height=dp(34), radius=7)
        tg_test_btn.bind(on_release=lambda _w: self.tg_test())
        row.add_widget(tg_save_btn)
        row.add_widget(tg_test_btn)
        self.tg_note = self._label(
            c, "Как подключить: в Telegram откройте @BotFather - /newbot - скопируйте токен сюда; напишите "
               "своему новому боту любое слово - «Найти мой чат» - «Сохранить» - «Проверить». На Android токен "
               "хранится в accounts-файле устройства (base64).", color=C["muted"], size=11)

        c = self._card(box, "УВЕДОМЛЕНИЯ ВО ВКОНТАКТЕ")
        self.vk_on = Toggle(text="Присылать то же, что в Telegram (итог дня - во время, заданное выше)",
                            height=dp(36), font_size=sp(11))
        self.vk_on.state = "down" if rules.get("vk_on") else "normal"
        self.vk_on.bind(on_release=lambda *_a: appcore.rules_set(vk_on=self.vk_on.state == "down"))
        c.add_widget(self.vk_on)
        row = self._row(c, dp(40))
        row.add_widget(self._plain("Ключ сообщества", size_hint_x=None, width=dp(118), font_size=sp(11)))
        has_vk = bool(appcore.vk_token())
        self.vk_token_input = Field(hint_text="сохранён" if has_vk else "vk1.a....", password=True,
                                    font_size=sp(12))
        row.add_widget(self.vk_token_input)
        row = self._row(c, dp(40))
        row.add_widget(self._plain("Собеседник", size_hint_x=None, width=dp(118), font_size=sp(11)))
        self.vk_peer_input = Field(hint_text="нажмите «Найти меня»", font_size=sp(12))
        self.vk_peer_input.text = str(rules.get("vk_peer") or "")
        row.add_widget(self.vk_peer_input)
        vk_find_btn = Flat(text="Найти меня", height=dp(32), radius=7, font_size=sp(10),
                           size_hint_x=None, width=dp(92))
        vk_find_btn.bind(on_release=lambda _w: self.vk_find_peer())
        row.add_widget(vk_find_btn)
        row = self._row(c, dp(38))
        vk_save_btn = Flat(text="Сохранить", height=dp(34), radius=7)
        vk_save_btn.bind(on_release=lambda _w: self.vk_save())
        vk_test_btn = Flat(text="Проверить", height=dp(34), radius=7)
        vk_test_btn.bind(on_release=lambda _w: self.vk_test())
        row.add_widget(vk_save_btn)
        row.add_widget(vk_test_btn)
        self.vk_note = self._label(
            c, "Как подключить: создайте сообщество ВКонтакте - «Управление» - «Сообщения»: включить; «Работа "
               "с API» - «Создать ключ» с правом «сообщения сообщества» - скопируйте ключ сюда; со своей "
               "страницы напишите сообществу любое слово - «Найти меня» - «Сохранить» - «Проверить».",
            color=C["muted"], size=11)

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
    def close_battle_view(self):
        popup = getattr(self, "battle_popup", None)
        if popup is not None:
            try:
                popup.dismiss()
            except Exception:                      # noqa: BLE001
                pass
            self.battle_popup = None

    def switch_slot(self, n):
        if n == self.slot:
            return
        self.close_battle_view()
        self.slot = n
        self.bot = self.bots[n]
        appcore.seed_settings(n)
        self._log_key = None
        self.apply_settings()

    def apply_settings(self):
        was = self._busy
        self._busy = True
        try:
            s = self.s = appcore.load_settings(self.slot)
            regions = appcore.regions_selected(s)
            for i, pick in enumerate(self.route_spinners):
                pick.text = appcore.REGION_NAMES.get(regions[i], appcore.NONE) \
                    if i < len(regions) else appcore.NONE
            point = s.get("point") if s.get("point") in dict(appcore.DUNGEON_MODES) else "all"
            for code, toggle in self.point_toggles.items():
                toggle.state = "down" if code == point else "normal"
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
            self.loot_toggle.state = "down" if s.get("loot_manual") else "normal"
            self.keep_toggle.state = "down" if s.get("keep_token", True) else "normal"
            self.zigzag_toggle.state = "down" if s.get("run_zigzag") else "normal"
            gather = bool(s.get("kill_all_at_end"))
            self.kill_all.state = "down" if gather else "normal"
            self.kill_one.state = "normal" if gather else "down"
            self.login_input.text = str(s.get("login") or "")
            self.pass_input.text = ""
            self.pass_input.password = True
            self.pass_show.state = "normal"
            self.set_view(s.get("farm_view") if s.get("farm_view") in appcore.VIEWS else "Журнал",
                          save=False)
            self._reload_chars()
            self._apply_rules_widgets()
            if s.get("char"):
                self.follow_skill_char(s.get("char"), force=True)
            else:
                self.reload_skills(char=None)
            self._account_note()
            self._paint_chips()
            self.refresh_rules_note()
        finally:
            self._busy = was

    def _apply_rules_widgets(self):
        """Общие настройки окна (сторож, Telegram, ВКонтакте) - в тумблеры и поля."""
        rules = appcore.rules()
        self.watchdog_toggle.state = "down" if rules.get("watchdog", True) else "normal"
        self.tg_on.state = "down" if rules.get("tg_on") else "normal"
        self.vk_on.state = "down" if rules.get("vk_on") else "normal"
        self.tg_chat_input.text = str(rules.get("tg_chat") or "")
        self.vk_peer_input.text = str(rules.get("vk_peer") or "")
        hour = f"{int(rules.get('tg_hour', 22)):02d}:00"
        self.tg_hour_pick.text = hour if hour in appcore.TG_HOURS else "22:00"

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
        for code, toggle in self.point_toggles.items():
            if toggle.state == "down":
                self.save(point=code)
                return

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
        name = self.char_spinner.text.strip()
        self.save(char=name)
        if name:
            self.follow_skill_char(name, force=True)

    def _sigil_changed(self):
        if self._busy:
            return
        self.save(sigil=self.sigil_toggle.state == "down")

    def _loot_changed(self):
        if self._busy:
            return
        self.save(loot_manual=self.loot_toggle.state == "down")

    def _keep_changed(self):
        if self._busy:
            return
        self.save(keep_token=self.keep_toggle.state == "down")

    def _zigzag_changed(self):
        if self._busy:
            return
        self.save(run_zigzag=self.zigzag_toggle.state == "down")

    def _killmode_changed(self):
        if self._busy:
            return
        self.save(kill_all_at_end=self.kill_all.state == "down")

    def _watchdog_changed(self):
        if self._busy:
            return
        appcore.rules_set(watchdog=self.watchdog_toggle.state == "down")

    def _tg_hour_changed(self):
        if self._busy:
            return
        try:
            hour = int(self.tg_hour_pick.text[:2])
        except (TypeError, ValueError):
            return
        appcore.rules_set(tg_hour=hour)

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
        was = self._busy
        self._busy = True
        try:
            self.char_spinner.values = names
            self.char_spinner.text = want if want in names else (names[0] if names else "")
        finally:
            self._busy = was

    def _paint_chips(self):
        for n, chip in enumerate(self.chips, 1):
            on = n == self.slot
            chip._bg = rgba(C["accent"] if on else C["field"])
            chip._bg_down = lighten(chip._bg, 0.12)
            chip.color = rgba(C["on_accent"] if on else C["text"])
            chip._state()
        login = appcore.mask_login(self.s.get("login") or "")
        self.head_acc.text = f"акк {self.slot} · {login}" if login else f"акк {self.slot}"

    # ---- навыки и герои дриады (как на ПК) ----
    def _skill_class_changed(self):
        if self._busy:
            return
        self.fill_skills()

    def reload_skills(self, char=None):
        """Список классов из skills_seen.json (общий для всех аккаунтов); char - персонаж аккаунта."""
        self.seen_skills = appcore.skills_seen()
        labels, mine = appcore.skill_class_labels(self.seen_skills, char)
        self.skill_classes = labels
        self.skill_char_found = mine is not None
        values = list(labels) or ["бот ещё не был в бою"]
        was = self._busy
        self._busy = True
        try:
            self.skill_spinner.values = values
            if mine is not None:
                self.skill_spinner.text = mine
            elif self.skill_spinner.text not in labels:
                self.skill_spinner.text = values[0]
        finally:
            self._busy = was
        self.fill_skills()

    def follow_skill_char(self, name, force=False):
        """Персонаж аккаунта стал известен - показать навыки его класса; класса ещё нет в списке -
        перечитывать файл раз в 30 с, пока не появится."""
        name = str(name or "").strip()
        if not name:
            return
        now = time.monotonic()
        if not force and name == self.skill_char and (
                self.skill_char_found or now - self.skill_char_at < 30.0):
            return
        self.skill_char, self.skill_char_at = name, now
        self.reload_skills(char=name)

    def _skills_on(self, clazz):
        return {str(s) for s in ((self.s.get("fight_skills") or {}).get(str(clazz)) or [])}

    def fill_skills(self):
        self.skills_grid.clear_widgets()
        self.skill_buttons = {}
        label = self.skill_spinner.text
        clazz = self.skill_classes.get(label)
        skills = ((self.seen_skills.get(clazz) or {}).get("skills") or {}) if clazz is not None else {}
        if not skills:
            self._label(self.skills_grid, "Запустите бота: после первого данжа здесь появятся умения персонажа. "
                                          "Пока - бот жмёт все.", color=C["muted"], size=11)
            self.skill_count.text = ""
            self.fill_pets()
            return
        on = self._skills_on(clazz)
        order = sorted(skills.items(), key=lambda kv: appcore.skill_label(kv[0], kv[1]))
        for sid, name in order:
            btn = Flat(text=appcore.skill_label(sid, name), height=dp(40), radius=8, font_size=sp(11),
                       bold=False)
            btn.bind(on_release=lambda _w, s=sid: self.toggle_skill(s))
            self.skills_grid.add_widget(btn)
            self.skill_buttons[sid] = btn
        self._style_skills(on, len(skills))
        self.fill_pets()

    def _style_skills(self, on, total):
        keys = set(self.skill_buttons)
        on = {s for s in on if s in keys}      # «жмёт 13 из 12» - отмечено старое умение не из списка
        any_on = bool(on)
        for sid, btn in self.skill_buttons.items():
            active = sid in on or not any_on
            btn._bg = rgba(C["field_hover"] if sid in on else C["card"])
            btn._bg_down = lighten(btn._bg, 0.12)
            btn.color = rgba(C["text"] if active else C["muted"])
            btn._state()
        self.skill_count.text = f"жмёт {len(on)} из {total}" if on else "жмёт все"

    def _save_skills(self, clazz, on):
        all_on = dict(self.s.get("fight_skills") or {})
        all_on[str(clazz)] = sorted({int(s) for s in on})
        self.save(fight_skills=all_on)
        self._style_skills(on, len(self.skill_buttons))

    def toggle_skill(self, sid):
        clazz = self.skill_classes.get(self.skill_spinner.text)
        if clazz is None:
            return
        on = self._skills_on(clazz)
        on.symmetric_difference_update({str(sid)})
        self._save_skills(clazz, on)

    def set_all_skills(self, value):
        clazz = self.skill_classes.get(self.skill_spinner.text)
        if clazz is None:
            return
        self._save_skills(clazz, set(self.skill_buttons) if value else set())

    def _pets_choice(self):
        """(первый, второй): первый - id призыва или 0 (любой); второй - id волков или -1 (не звать)."""
        got = (self.s.get("fight_pets") or {}).get("3")
        first, second = 0, appcore.PET_WOLVES
        if isinstance(got, dict):
            try:
                first = int(got.get("first") or 0)
            except (TypeError, ValueError):
                first = 0
            second = appcore.PET_WOLVES if got.get("second", True) else -1
        return first, second

    def pick_pet(self, title, sid):
        first, second = self._pets_choice()
        if title == "Первый герой":
            first = sid
        else:
            second = sid
        pets = dict(self.s.get("fight_pets") or {})
        pets["3"] = {"first": first or None, "second": second != -1}
        self.save(fight_pets=pets)
        self.fill_pets()

    def _show_pets_card(self, show):
        if show:
            if self.pets_card.parent is None:
                self.pets_slot.add_widget(self.pets_card)
        else:
            if self.pets_card.parent is not None:
                self.pets_slot.remove_widget(self.pets_card)

    def fill_pets(self):
        """Окно героев - только у дриады."""
        clazz = self.skill_classes.get(self.skill_spinner.text)
        if str(clazz) != "3":
            self._show_pets_card(False)
            return
        self._show_pets_card(True)
        first, second = self._pets_choice()
        for (title, sid), btn in self.pet_buttons.items():
            on = sid == (first if title == "Первый герой" else second)
            btn._bg = rgba(C["field_hover"] if on else C["card"])
            btn._bg_down = lighten(btn._bg, 0.12)
            btn.color = rgba(C["text"] if on else C["muted"])
            btn._state()

    # ---- предметы (постфарм) ----
    def refresh_rules_note(self):
        if not hasattr(self, "v_rules"):
            return
        rules = inventory.clean_rules((self.s or {}).get("item_rules"))
        seen = len(appcore.items_seen())
        counts = {r: sum(1 for v in rules.values() if v == r) for r in inventory.RULES}
        self.v_rules.text = (f"Известно предметов: {seen}  ·  своё правило: продавать {counts['sell']}, "
                             f"в банк {counts['bank']}, не трогать {counts['keep']}")

    def open_items(self):
        if self.items_popup is not None:
            try:
                self.items_popup.popup.dismiss()
            except Exception:                      # noqa: BLE001
                pass
        self.items_popup = ItemsPopup(self, self.slot)
        self.items_popup.open()

    def reset_items(self):
        self._confirm("Предметы", "Сбросить все свои правила предметов на «Авто»?", self._do_reset_items)

    def _do_reset_items(self):
        self.save(item_rules={})
        self.refresh_rules_note()
        if self.items_popup is not None:
            self.items_popup.rules = {}
            self.items_popup.render()
        self.toast("Правила предметов сброшены")

    # ---- запуск и остановка, сторож, продление входа ----
    def _slot_alive(self, n, st=None, now=None):
        st = appcore.status(n) if st is None else (st or {})
        now = now or time.time()
        try:
            fresh = now - float(st.get("updated") or 0) < appcore.BOT_ALIVE_GAP
        except (TypeError, ValueError):
            fresh = False
        return self.bots[n].alive() or bool(st.get("running") and fresh)

    def alive(self, n=None):
        n = self.slot if n is None else n
        return self._slot_alive(n)

    def toggle_run(self):
        if self.alive(self.slot):
            self.stop_bot()
        else:
            self.start_bot()

    def start_bot(self):
        if self.alive(self.slot):
            return
        login = str((self.s or {}).get("login") or "").strip()
        if not login:
            self.show_tab("Аккаунт")
            self.toast("Сначала введите почту и пароль на вкладке «Аккаунт»")
            return
        if not appcore.has_password(login) and not appcore.token_alive(self.slot, login):
            self.show_tab("Аккаунт")
            self.toast("Введите почту и пароль на вкладке «Аккаунт» и нажмите «Сохранить вход».")
            return
        for n in range(1, appcore.MAX_SLOTS + 1):
            if n == self.slot:
                continue
            other = str(appcore.load_settings(n).get("login") or "")
            if other and other.casefold() == login.casefold() and (
                    self._slot_alive(n) or n in self.restart_at):
                self.toast(f"Эта почта уже фармит на «Акк {n}». Два бота на одном аккаунте выбивают друг друга.")
                return
        char = self.char_spinner.text.strip()
        if not char and appcore.chars(login):
            self.show_tab("Герой")
            self.toast("Выберите персонажа на вкладке «Герой».")
            return
        if char != str(self.s.get("char") or ""):
            self.save(char=char)
        args = appcore.build_args(appcore.load_settings(self.slot), self.slot)
        self.s["run_args"] = args
        try:
            appcore.save_settings(self.slot, autorun=True, run_args=args)
        except OSError:
            pass
        self.restart_quiet.discard(self.slot)
        if not self.launch(self.slot, args):
            self.toast("Не смог запустить бота")
            return
        self.toast("Бот запущен" + (f" (аккаунт {self.slot})" if self.slot > 1 else ""))

    def launch(self, n, run_args):
        """Запустить бота аккаунта n (probe_login.py с ключами run_args)."""
        try:
            os.remove(appcore.slot_path(n, "stop.flag", create=False))
        except OSError:
            pass
        self.stop_keeper(n)
        try:
            self.bots[n].start(n, run_args)
        except OSError as e:
            appcore.slot_note(n, f"не смог запустить бота: {e}")
            return False
        self.watch[n].begin()
        self.restart_at.pop(n, None)
        self._start_bg_service()        # окно можно свернуть и заблокировать - бот останется в фоне
        return True

    def stop_bot(self):
        n = self.slot
        if not self._slot_alive(n):
            return
        appcore.stop(n)
        try:
            appcore.save_settings(n, autorun=False)   # остановлен человеком - сторож не трогает
        except OSError:
            pass
        self.restart_at.pop(n, None)
        self.toast("Остановка: бот закончит данж (если внутри) и выйдет")

    def kill_slot(self, n, phase="прерван"):
        bot = self.bots[n]
        try:
            bot.kill()
        except Exception:                          # noqa: BLE001
            pass
        try:
            bot.kill_remote(n)
        except Exception:                          # noqa: BLE001
            pass
        appcore.mark_stopped(n, phase)

    def kill_bot(self):
        n = self.slot
        if not self._slot_alive(n) and self.bots[n].own_pid() is None:
            self.toast("Бот не запущен")
            return
        try:
            appcore.save_settings(n, autorun=False)
        except OSError:
            pass
        self.restart_at.pop(n, None)
        self.kill_slot(n, "прерван")
        self.toast("Процесс прерван")

    def summary_toggle(self, n):
        """Старт/Стоп из сводки: свой - как СТАРТ/СТОП; чужой - по тем же ключам, что в прошлый раз."""
        now = time.time()
        alive = self._slot_alive(n, None, now)
        if n == self.slot:
            if alive:
                self.stop_bot()
            elif n in self.restart_at:
                self.restart_at.pop(n, None)
                try:
                    appcore.save_settings(n, autorun=False)
                except OSError:
                    pass
                self.toast("Запланированный запуск отменён")
            else:
                self.start_bot()
        elif alive or n in self.restart_at:
            self.restart_at.pop(n, None)
            try:
                appcore.save_settings(n, autorun=False)
            except OSError:
                pass
            if alive:
                appcore.stop(n)
                appcore.slot_note(n, "остановка из сводки: бот закончит данж (если внутри) и выйдет")
                self.toast(f"Остановка аккаунта {n}")
        else:
            s = appcore.load_settings(n)
            args = s.get("run_args")
            if not isinstance(args, list):
                self.switch_slot(n)
                self.show_tab("Фарм")
                self.toast(f"Аккаунт {n} ещё не запускали из окна - проверьте настройки и нажмите СТАРТ.")
                return
            try:
                appcore.save_settings(n, autorun=True)
            except OSError:
                pass
            self.restart_quiet.add(n)
            self.restart_slot(n, note="запуск из сводки (те же настройки, что в прошлый раз)")
        self._sum_at = 0.0
        self._refresh_summary(time.time(), force=True)

    def restart_slot(self, n, note=None):
        self.restart_at.pop(n, None)
        quiet = n in self.restart_quiet
        self.restart_quiet.discard(n)
        s = appcore.load_settings(n)
        args = s.get("run_args")
        if not s.get("autorun") or not isinstance(args, list) or self._slot_alive(n):
            return
        login = str(s.get("login") or "")
        for k in range(1, appcore.MAX_SLOTS + 1):   # та же почта уже фармит на другом аккаунте - не мешать ей
            if k != n and login and self._slot_alive(k) and \
                    str(appcore.load_settings(k).get("login") or "").casefold() == login.casefold():
                appcore.slot_note(n, f"не запускаю: эта почта уже работает на «Акк {k}»")
                return
        try:
            self.bots[n].kill_remote(n)             # сирота от прошлого запуска окна
        except Exception:                          # noqa: BLE001
            pass
        if not self.launch(n, args):
            return
        if not quiet:
            self.watch[n].restarts.append(time.time())
        appcore.slot_note(n, note or ("запуск после включения ПК" if quiet else "перезапуск бота"))

    def supervise(self, now=None):
        """Раз в SUPERVISE_EVERY: сторож ботов, запущенных окном, и поводы для уведомлений."""
        now = now or time.time()
        if now < self.sup_next:
            return
        self.sup_next = now + appcore.SUPERVISE_EVERY
        if now >= self._tidy_at:               # журналы: вчерашние - в архив, старше 7 дней - вон
            self._tidy_at = now + logclean.CHECK_EVERY
            try:
                logclean.tidy(now=now)
            except Exception:                  # noqa: BLE001
                pass
        rules = appcore.rules()
        for n in range(1, appcore.MAX_SLOTS + 1):
            st = appcore.status(n)
            self.notify_slot(n, st, rules, now)
            if n in self.restart_at:
                if now >= self.restart_at[n]:
                    self.restart_slot(n)
                continue
            p = self.bots[n]
            if self.watch[n].started is None:
                continue
            if not rules.get("watchdog", True) or not appcore.load_settings(n).get("autorun"):
                if p.own_pid() is None:
                    self.watch[n].started = None
                continue
            alive = p.own_pid() is not None
            what = self.watch[n].check(st, alive, now)
            if not what:
                continue
            self.watch[n].started = None
            if not supervisor.can_restart(st):
                try:
                    appcore.save_settings(n, autorun=False)
                except OSError:
                    pass
                appcore.slot_note(n, f"бот остановился: {st.get('phase')} - сам не перезапускаю, нужен человек")
                appcore.tell(n, f"{st.get('phase')}. Бот остановлен, сам не перезапускаю - проверьте почту и пароль.",
                             rules)
                continue
            if alive:
                self.kill_slot(n, phase="перезапуск сторожем")
            pause = self.watch[n].restart_pause(now)
            self.restart_at[n] = now + pause
            code = ""
            if not alive:
                code_val = p.last_code
                if code_val is None and p.proc is not None:
                    code_val = p.proc.returncode
                if code_val is not None:
                    code = f", код {code_val}"
            when = appcore.fmt_pause(pause)
            appcore.slot_note(n, f"бот {supervisor.REASONS[what]}{code} - перезапуск через {when}")
            appcore.tell(n, f"бот {supervisor.REASONS[what]}{code}. Перезапускаю через {when}.", rules)
        self.daily_report(rules, now)

    def notify_slot(self, n, st, rules, now):
        if not appcore.tell_on(rules):
            return
        want = st.get("captcha") if self._slot_alive(n, st, now) else None
        at = want.get("at") if isinstance(want, dict) else None
        if at and self.captcha_told.get(n) != at:
            self.captcha_told[n] = at
            appcore.tell(n, "сайт спросил капчу - введите её в окне бота (бот ждёт 5 мин).", rules)
        day, _session, _cur = appcore.stats_snapshot(n)
        k = self.deaths[n].feed(int(day.get("deaths") or 0), now)
        if k:
            appcore.tell(n, f"{k} смерти за последний час - проверьте персонажа и маршрут.", rules)

    def daily_report(self, rules, now):
        if not ((rules.get("tg_on") and rules.get("tg_chat")) or (rules.get("vk_on") and rules.get("vk_peer"))):
            return
        day_key = notify.daily_due(rules.get("tg_hour", 22), rules.get("tg_last_day"), now)
        if not day_key:
            return
        appcore.rules_set(tg_last_day=day_key)
        appcore.tell(None, appcore.daily_report_text(), appcore.rules())

    def keep_tick(self, now=None):
        """«Держать вход» каждого аккаунта: бот стоит, продлённому токену больше 2 ч - продлить коротким входом."""
        now = now or time.time()
        if now < self.keep_next:
            return
        self.keep_next = now + appcore.KEEP_CHECK
        if "Вход" in getattr(self, "proc_labels", {}):
            self.proc_labels["Вход"].text = "Вход: " + appcore.token_text(self.slot, now)
        for n in range(1, appcore.MAX_SLOTS + 1):
            keeper = self.keepers.get(n)
            if keeper is not None:
                if keeper.poll() is None:
                    continue
                if keeper.returncode != 0:
                    self.keep_retry[n] = now + token_keep.KEEP_RETRY
                self.keepers.pop(n, None)
            tok = appcore.token_info(n)
            settings = appcore.load_settings(n)
            if (not tok or not settings.get("keep_token", True) or self._slot_alive(n, now=now)
                    or now < self.keep_retry.get(n, 0) or not token_keep.due(tok, now)):
                continue
            try:
                self.keepers[n] = botproc.start_keeper(n, tok["login"])
            except OSError:
                self.keep_retry[n] = now + token_keep.KEEP_RETRY

    def stop_keeper(self, n):
        """Перед запуском бота аккаунта n - короткий вход продления не должен ему мешать."""
        keeper = self.keepers.pop(n, None)
        if keeper is not None and keeper.poll() is None:
            try:
                keeper.wait(20)
            except Exception:                      # noqa: BLE001 - TimeoutExpired и т. п.
                keeper.kill()

    def _async(self, work, done):
        """Запрос в сеть (Telegram/ВКонтакте) в фоне; done(результат) - уже в потоке Kivy."""
        box = {}

        def run():
            try:
                box["v"] = work()
            except Exception as e:                 # noqa: BLE001
                box["v"] = e

        threading.Thread(target=run, daemon=True).start()

        def poll(_dt):
            if "v" not in box:
                return True
            res = box["v"]
            try:
                done(res)
            except Exception as e:                 # noqa: BLE001
                print("async:", e)
            return False

        Clock.schedule_interval(poll, 0.2)

    # ---- уведомления Telegram / ВКонтакте ----
    def _set_note(self, label, text, ok=None):
        label.text = text
        color = C["muted"] if ok is None else (C["good"] if ok else C["warn"])
        label.color = rgba(color)

    def tg_save(self, quiet=False):
        tok = self.tg_token_input.text.strip()
        if tok:
            appcore.tg_set_token(tok)
            self.tg_token_input.text = ""          # токен в поле не держим
            self.tg_token_input.hint_text = "сохранён"
        chat = self.tg_chat_input.text.strip()
        appcore.rules_set(tg_chat=chat)
        if not quiet:
            ok = bool(appcore.tg_token() and chat)
            self._set_note(self.tg_note, "Сохранено." if ok else "Нужны и токен бота, и номер чата.", ok)

    def tg_find_chat(self):
        tok = self.tg_token_input.text.strip() or appcore.tg_token()
        self._set_note(self.tg_note, "Ищу…")

        def done(res):
            chat, err = res if isinstance(res, tuple) else (None, str(res))
            if chat:
                self.tg_chat_input.text = str(chat)
                self.tg_save(quiet=True)
                self._set_note(self.tg_note, "Чат найден и сохранён. Нажмите «Проверить».", True)
            else:
                self._set_note(self.tg_note, f"Не нашёл: {err}", False)

        self._async(lambda: appcore.tg_find_chat(tok), done)

    def tg_test(self):
        self.tg_save(quiet=True)
        chat = self.tg_chat_input.text.strip()
        self._set_note(self.tg_note, "Отправляю…")

        def done(res):
            ok, err = res if isinstance(res, tuple) else (False, str(res))
            self._set_note(self.tg_note, "Сообщение отправлено - проверьте Telegram." if ok
                           else f"Не отправилось: {err}", bool(ok))

        self._async(lambda: appcore.tg_send_now(
            "OVK: проверка связи - уведомления бота будут приходить сюда.", chat=chat), done)

    def vk_save(self, quiet=False):
        tok = self.vk_token_input.text.strip()
        if tok:
            appcore.vk_set_token(tok)
            self.vk_token_input.text = ""          # ключ в поле не держим
            self.vk_token_input.hint_text = "сохранён"
        peer = self.vk_peer_input.text.strip()
        appcore.rules_set(vk_peer=peer)
        if not quiet:
            ok = bool(appcore.vk_token() and peer)
            self._set_note(self.vk_note, "Сохранено." if ok else "Нужны и ключ сообщества, и номер собеседника.", ok)

    def vk_find_peer(self):
        tok = self.vk_token_input.text.strip() or appcore.vk_token()
        self._set_note(self.vk_note, "Ищу…")

        def done(res):
            peer, err = res if isinstance(res, tuple) else (None, str(res))
            if peer:
                self.vk_peer_input.text = str(peer)
                self.vk_save(quiet=True)
                self._set_note(self.vk_note, "Нашёл и сохранил. Нажмите «Проверить».", True)
            else:
                self._set_note(self.vk_note, f"Не нашёл: {err}", False)

        self._async(lambda: appcore.vk_find_peer(tok), done)

    def vk_test(self):
        self.vk_save(quiet=True)
        peer = self.vk_peer_input.text.strip()
        self._set_note(self.vk_note, "Отправляю…")

        def done(res):
            ok, err = res if isinstance(res, tuple) else (False, str(res))
            self._set_note(self.vk_note, "Сообщение отправлено - проверьте ВКонтакте." if ok
                           else f"Не отправилось: {err}", bool(ok))

        self._async(lambda: appcore.vk_send_now(
            "OVK: проверка связи - уведомления бота будут приходить сюда.", peer=peer), done)

    # ---- аккаунт ----
    def save_account(self):
        login = self.login_input.text.strip()
        password = self.pass_input.text
        if "@" not in login:
            self.toast("Введите почту аккаунта игры.")
            return
        if not password and not appcore.has_password(login):
            self.toast("Введите пароль.")
            return
        try:
            appcore.remember(login, password or None)
        except Exception as e:                     # noqa: BLE001
            self.toast(f"Не смог сохранить: {e}")
            return
        self.pass_input.text = ""
        self.pass_show.state = "normal"
        self.pass_input.password = True
        self.save(login=login)
        self._chars_for = None
        self._reload_chars(force=True)
        self._paint_chips()
        self._account_note()
        self.toast("Вход сохранён" if password else "Логин сохранён (пароль остался прежним)")

    def forget_account(self):
        login = self.login_input.text.strip() or str((self.s or {}).get("login") or "")
        if not login or not appcore.has_password(login):
            self.toast("Сохранённого пароля для этой почты нет")
            return
        self._confirm("Аккаунт", f"Забыть сохранённый пароль {appcore.mask_login(login)}?",
                      lambda: self._do_forget(login))

    def _do_forget(self, login):
        appcore.forget(login)
        self._account_note()
        self.toast(f"Пароль для {appcore.mask_login(login)} забыт")

    def _account_note(self):
        login = str((self.s or {}).get("login") or "").strip()
        if not login:
            self.acc_note.text = "Введите почту и пароль аккаунта игры и нажмите «Сохранить вход»."
            return
        parts = [f"Почта: {appcore.mask_login(login)}"]
        if appcore.has_password(login):
            parts.append("пароль сохранён - бот входит сам")
        else:
            parts.append("пароля нет - введите его и нажмите «Сохранить вход»")
        if appcore.token_alive(self.slot, login):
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

    # ---- всплывающие сообщения ----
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

    def _confirm(self, title, text, on_yes):
        box = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))
        box.add_widget(Wrap(text=str(text), font_size=sp(13), color=rgba(C["text"])))
        row = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
        yes = Flat(text="Да", bg=C["accent"], fg=C["on_accent"])
        no = Flat(text="Отмена")
        row.add_widget(yes)
        row.add_widget(no)
        box.add_widget(row)
        popup = Popup(title=title, content=box, size_hint=(0.86, 0.34),
                      separator_color=rgba(C["accent"]))

        def ok(*_a):
            popup.dismiss()
            try:
                on_yes()
            except Exception as e:                 # noqa: BLE001
                self.toast(str(e))

        yes.bind(on_release=ok)
        no.bind(on_release=lambda *_a: popup.dismiss())
        popup.open()
        return popup

    def open_battle_view(self):
        if self.battle_popup is not None:
            return
        self.battle_popup = BattlePopup(self, self.slot)
        self.battle_popup.open()

    # ---- обновление экрана ----
    @staticmethod
    def _style_btn(btn, bg, fg):
        btn._bg = rgba(bg)
        btn._bg_down = lighten(btn._bg, 0.12)
        btn.color = rgba(fg)
        btn._state()

    def tick(self, _dt):
        now = time.time()
        st = appcore.status(self.slot)
        alive = self._slot_alive(self.slot, st, now)
        stopping = bool(st.get("stopping")) and alive
        if stopping:
            self.run_btn.text = "…   ОСТАНОВКА"
            self._style_btn(self.run_btn, C["field"], C["muted"])
        elif alive:
            self.run_btn.text = "■   СТОП"
            self._style_btn(self.run_btn, "#2a1610", C["danger"])
        else:
            self.run_btn.text = "СТАРТ"
            self._style_btn(self.run_btn, C["accent"], C["on_accent"])
        self._update_banner()
        try:
            hero_name = ((st.get("hero") or {}).get("name") if isinstance(st.get("hero"), dict)
                         else None) or st.get("char")
            self.follow_skill_char(hero_name)
            if self.tab == "Сводка":
                self._refresh_summary(now)
            elif self.tab == "Фарм":
                self._refresh_farm(st, now)
            elif self.tab == "Герой":
                self._refresh_hero(st, alive)
            elif self.tab == "Локации":
                self._refresh_places(st)
            elif self.tab == "Постфарм":
                if now - self._rules_at >= 3.0:
                    self._rules_at = now
                    self.refresh_rules_note()
            elif self.tab == "Аккаунт":
                self._refresh_account()
        except Exception as e:                     # noqa: BLE001 - окно не должно падать от данных бота
            print("tick:", e)
        try:
            self.keep_tick(now)
        except Exception as e:                     # noqa: BLE001
            print("keep:", e)
        try:
            self.supervise(now)
        except Exception as e:                     # noqa: BLE001
            print("supervise:", e)
        if self._bg_started and not self.restart_at and \
                not any(self._slot_alive(n, now=now) for n in range(1, appcore.MAX_SLOTS + 1)):
            self._stop_bg_service()     # ботов нет - служба и wakelock больше не нужны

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

    def _summary_state(self, n, st, now):
        """(текст плашки, цвет, работает ли) - как panel.summary_state."""
        alive = self._slot_alive(n, st, now)
        if n in self.restart_at and not alive:
            return f"●  ЗАПУСК {appcore.fmt_secs(self.restart_at[n] - now)}", C["warn"], False
        if not alive:
            return "●  ОСТАНОВЛЕН", C["muted"], False
        if st.get("captcha"):
            return "●  ЖДЁТ КАПЧУ", C["danger"], True
        if st.get("stopping"):
            return "●  ОСТАНОВКА", C["warn"], True
        if (st.get("wait_until") or 0) > now:
            return f"●  ЖДЁТ {appcore.fmt_secs(st['wait_until'] - now)}", C["warn"], True
        return "●  РАБОТАЕТ", C["good"], True

    def _refresh_summary(self, now, force=False):
        if not force and now - self._sum_at < 1.0:
            return
        self._sum_at = now
        for n, (who, pill, lines, run) in self.sum_rows.items():
            st = appcore.status(n)
            s = self.s if n == self.slot else appcore.load_settings(n)
            login = str(s.get("login") or "")
            char = st.get("char") or s.get("char") or ""
            hero = st.get("hero") or {}
            extra = (f", ур. {hero['level']}" if hero.get("level") is not None else "")
            if hero.get("money") is not None:
                extra += f"  ·  {appcore.fmt_money(hero['money'])}"
            who.text = (appcore.mask_login(login) if login else "почта не задана") + \
                       (f"  ·  {char}" if char else "") + extra + ("   ◀ в окне" if n == self.slot else "")
            text, color, alive = self._summary_state(n, st, now)
            pill.text = text
            pill.color = rgba(color)
            run.text = "Стоп" if alive or n in self.restart_at else "Старт"
            if alive:
                w = st.get("world") or {}
                where = st.get("phase") or appcore.NONE
                if w.get("region"):
                    where += f"  ·  {w['region']}" + (f", {w['map_name']}" if w.get("map_name") else "") + \
                             f" (карта {w.get('map', appcore.NONE)})"
                prog = st.get("region_progress") or {}
                if prog.get("total") and prog.get("map") == w.get("map"):
                    where += f"  ·  регион пройден на {appcore.region_percent(prog)}%"
                started = st.get("started")
                lines[0].text = where + (f"  ·  работает {appcore.fmt_duration(now - started)}"
                                         if started else "")
                bt = st.get("battle")
                if bt:
                    hp, mhp = bt.get("hp"), bt.get("mhp")
                    lines[1].text = (f"Бой: здоровье {hp}/{mhp}  ·  комнат {bt.get('rooms', 0)}"
                                     if mhp else f"Бой: комнат {bt.get('rooms', 0)}")
                else:
                    lines[1].text = (f"Данжей пройдено за запуск: {st.get('runs') or 0}" +
                                     (f"  ·  переподключений {st['reconnects']}" if st.get("reconnects") else ""))
            else:
                phase = st.get("phase")
                lines[0].text = f"Последнее: {phase}" if phase else "Бот не запускался"
                lines[1].text = ""
            last = appcore.mask_text(st.get("last_log") or "")
            lines[2].text = ("Последнее в журнале: " + last[-160:]) if last else ""
            lines[3].text = appcore.day_line(n)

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

    def _refresh_hero(self, st, alive=True):
        h = st.get("hero") or {}
        b = st.get("battle") or {}
        lvl, exp, prev, nxt = h.get("level"), h.get("exp"), h.get("prev_exp"), h.get("next_exp")
        self.h_level.text = f"Уровень {lvl}" if lvl is not None else "Уровень —"
        if exp is not None and nxt is not None and prev is not None and nxt > prev:
            frac = max(0.0, min(1.0, (exp - prev) / float(nxt - prev)))
            self.h_exp_bar.set(frac)
            self.h_exp.text = (f"{group_num(exp - prev)} / {group_num(nxt - prev)} опыта  ·  "
                               f"{frac * 100:.0f}%")
        else:
            self.h_exp_bar.set(1.0 if lvl else 0.0)
            self.h_exp.text = f"опыт {group_num(exp)}" if exp is not None else ""
        hp, mhp = (b.get("hp"), b.get("mhp")) if b.get("mhp") else (h.get("hp"), h.get("max_hp"))
        if hp is not None and mhp:
            frac = hp / float(mhp) if mhp else 0
            color = C["good"] if frac > 0.6 else C["warn"] if frac > 0.3 else C["danger"]
            self.h_tiles["hp"].set(f"{group_num(hp)} / {group_num(mhp)}", color)
        else:
            self.h_tiles["hp"].set(f"макс {group_num(mhp)}" if mhp else appcore.NONE)
        money = h.get("money")
        self.h_tiles["money"].set(appcore.fmt_money(money) if money is not None else appcore.NONE)
        bank = h.get("bank")
        self.h_tiles["bank"].set(appcore.fmt_money(bank) if bank is not None else "не открывал")
        plat = h.get("platinum")
        if plat is not None:
            try:
                ptext = f"{float(plat) / appcore.PLATINUM_K:.2f}".rstrip("0").rstrip(".")
            except (TypeError, ValueError):
                ptext = appcore.NONE
        else:
            ptext = appcore.NONE
        self.h_tiles["platinum"].set(ptext)
        notes = []
        started = st.get("started")
        if alive and exp is not None and started:
            mark = self.exp_mark.get(self.slot)
            if mark is None or mark[0] != started:
                mark = self.exp_mark[self.slot] = (started, time.time(), exp)
            got, spent = exp - mark[2], time.time() - mark[1]
            if spent >= 600 and got > 0:
                rate = got / (spent / 3600.0)
                notes.append(f"опыт: +{group_num(got)} за этот запуск, ~{group_num(rate)} в час")
                if nxt is not None and nxt > exp:
                    notes.append(f"до уровня ~{appcore.fmt_duration((nxt - exp) / rate * 3600)}")
            elif got > 0:
                notes.append(f"опыт: +{group_num(got)} за этот запуск")
        if h.get("money_gained"):
            notes.append(f"золото за вход {appcore.fmt_money(h['money_gained'], sign=True)}")
        if h.get("level_ups"):
            notes.append(f"уровней за вход +{h['level_ups']}")
        prem = h.get("premium_until")
        if prem:
            notes.append("премиум до " + time.strftime("%d.%m %H:%M", time.localtime(prem)) if prem > time.time()
                         else "премиума нет")
        if h.get("sharp"):
            notes.append(f"усиление {h['sharp']}")
        if not h:
            notes.append("цифры появятся, когда бот войдёт в игру")
        elif not alive:
            notes.append("последнее известное (бот остановлен)")
        self.h_note.text = "  ·  ".join(notes)

        proc = self.proc_labels
        pid = self.bots[self.slot].own_pid()
        if pid:
            proc_text = f"работает (pid {pid})"
        elif alive:
            proc_text = "работает (запущен не из окна)"
        elif "code" in st:
            proc_text = f"остановлен, код {st.get('code')}"
        else:
            proc_text = appcore.NONE
        proc["Процесс"].text = "Процесс: " + proc_text
        proc["Аккаунт"].text = "Аккаунт: " + str(st.get("account") or appcore.NONE)
        proc["Персонаж"].text = "Персонаж: " + str(st.get("char") or "первый на аккаунте")
        mode = str(st.get("mode") or appcore.NONE)
        if st.get("mode") and not st.get("fight", True):
            mode += ", без боя"
        proc["Режим"].text = "Режим: " + mode
        proc["Вход"].text = "Вход: " + appcore.token_text(self.slot)

        w = st.get("world") or {}
        wl = self.world_labels
        if w:
            wl["Карта / узел"].text = ("Карта / узел: " + (f"{w['map_name']} · " if w.get("map_name") else "")
                                       + f"карта {w.get('map', appcore.NONE)} · узел {w.get('node', appcore.NONE)}")
        else:
            wl["Карта / узел"].text = "Карта / узел: " + appcore.NONE
        t = w.get("turns")
        wl["Ходы"].text = "Ходы: " + (f"{t[0]} / {t[1]}" if t else appcore.NONE)
        if w.get("moving_to"):
            move = f"к узлу {w['moving_to']}" + (f", ещё {w['eta']} с" if w.get("eta") else "")
        else:
            move = "стоит" if w else appcore.NONE
        wl["Движение"].text = "Движение: " + move
        wl["Рядом / сумка"].text = ("Рядом / сумка: " + (f"{w.get('nearby', 0)} игроков · "
                                                         f"{w.get('items', 0)} видов предметов")
                                    if w else appcore.NONE)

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
