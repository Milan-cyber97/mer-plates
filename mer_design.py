from pathlib import Path

from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "assets" / "images"

# MER PLATES 2.0 — premium mobile design
BLACK = (0.035, 0.037, 0.042, 1)
SURFACE = (0.092, 0.096, 0.105, 1)
SURFACE_LIGHT = (0.14, 0.145, 0.15, 1)
GOLD = (0.96, 0.73, 0.36, 1)
WHITE = (0.97, 0.96, 0.93, 1)
MUTED = (0.68, 0.68, 0.68, 1)


def rounded(widget, color=SURFACE, radius=16):
    with widget.canvas.before:
        fill = Color(*color)
        shape = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)],
        )

    widget.bind(
        pos=lambda obj, value: setattr(
            shape, "pos", value
        ),
        size=lambda obj, value: setattr(
            shape, "size", value
        ),
    )

    widget.design_fill = fill
    return widget


def text(
    value,
    size=15,
    color=WHITE,
    height=34,
    bold=False,
    align="left",
):
    label = Label(
        text=str(value),
        font_size=f"{size}sp",
        color=color,
        bold=bold,
        halign=align,
        valign="middle",
        size_hint_y=None,
        height=dp(height),
        shorten=True,
        shorten_from="right",
    )

    label.bind(
        size=lambda obj, value: setattr(
            obj, "text_size", value
        )
    )

    return label


def button(
    title,
    callback,
    primary=False,
    height=52,
):
    widget = Button(
        text=title,
        size_hint_y=None,
        height=dp(height),
        font_size="14sp",
        bold=True,
        background_normal="",
        background_down="",
        background_color=(0, 0, 0, 0),
        color=BLACK if primary else WHITE,
    )

    rounded(
        widget,
        GOLD if primary else SURFACE_LIGHT,
        14,
    )

    widget.bind(on_release=callback)
    return widget


def card(height=180, padding=12):
    widget = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        height=dp(height),
        padding=dp(padding),
        spacing=dp(10),
    )

    rounded(widget, SURFACE, 18)
    return widget


def photo(filename, height=190):
    path = IMAGE_DIR / filename

    if path.is_file():
        return Image(
            source=str(path),
            size_hint_y=None,
            height=dp(height),
            fit_mode="cover",
        )

    return text(
        "MER PLATES",
        size=20,
        color=GOLD,
        height=height,
        bold=True,
        align="center",
    )


def section_title(title):
    return text(
        title,
        size=21,
        color=WHITE,
        height=48,
        bold=True,
    )


def subtitle(title):
    return text(
        title,
        size=12,
        color=MUTED,
        height=28,
    )
