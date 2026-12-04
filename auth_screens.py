from pathlib import Path
import re
from kivy.core.window import Window
from kivy.graphics import Rectangle, Line
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Line
from kivy.uix.widget import Widget
from kivy.uix.scrollview import ScrollView
from session_guard import session_guard, start_request

from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import Screen

from cloud import cloud, CloudError


DARK = (0.055, 0.055, 0.055, 1)
GOLD = (0.79, 0.65, 0.42, 1)
CREAM = (0.96, 0.94, 0.90, 1)
CARD = (0.12, 0.12, 0.12, 1)


def message(title, text):
    from booking import show_message
    show_message(title, text)


def field(hint, password=False):
    return TextInput(
        hint_text=hint,
        password=password,
        multiline=False,
        size_hint_y=None,
        height=dp(58),
        background_normal="",
        background_active="",
        background_color=CARD,
        foreground_color=CREAM,
        hint_text_color=(0.65, 0.65, 0.65, 1),
        cursor_color=GOLD,
        padding=[dp(16), dp(16)],
        font_size="15sp",
    )


def button(text, callback, primary=True):
    widget = Button(
        text=text,
        bold=True,
        font_size="14sp",
        size_hint_y=None,
        height=dp(56),
        background_normal="",
        background_color=GOLD if primary else CARD,
        color=DARK if primary else GOLD,
    )
    widget.bind(on_release=callback)
    return widget


def auth_label(text, size, colour, height, bold=False):
    return Label(
        text=text,
        color=colour,
        bold=bold,
        font_size=f"{size}sp",
        size_hint_y=None,
        height=dp(height),
        halign="center",
        valign="middle",
    )



def luxury_surface(widget, fill, border_color=None, radius=18):
    with widget.canvas.before:
        Color(*fill)
        background = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)],
        )
        border = None
        if border_color:
            Color(*border_color)
            border = Line(
                rounded_rectangle=(
                    widget.x, widget.y,
                    widget.width, widget.height,
                    dp(radius),
                ),
                width=1.1,
            )

    def update(*_):
        background.pos = widget.pos
        background.size = widget.size
        if border:
            border.rounded_rectangle = (
                widget.x, widget.y,
                widget.width, widget.height,
                dp(radius),
            )

    widget.bind(pos=update, size=update)


def luxury_label(text, size, colour, height, bold=False):
    label = Label(
        text=text,
        color=colour,
        font_size=f"{size}sp",
        bold=bold,
        size_hint_y=None,
        height=dp(height),
        halign="center",
        valign="middle",
    )
    label.bind(size=lambda w, v: setattr(w, "text_size", v))
    return label


def luxury_field(hint, password=False):
    entry = TextInput(
        hint_text=hint,
        password=password,
        multiline=False,
        size_hint_y=None,
        height=dp(58),
        background_normal="",
        background_active="",
        background_color=(0, 0, 0, 0),
        foreground_color=CREAM,
        hint_text_color=(0.68, 0.65, 0.61, 1),
        cursor_color=GOLD,
        selection_color=(0.65, 0.52, 0.32, 0.45),
        padding=[dp(16), dp(17), dp(16), dp(12)],
        font_size="15sp",
        write_tab=False,
    )
    luxury_surface(
        entry,
        (0.15, 0.13, 0.115, 1),
        (0.42, 0.34, 0.23, 1),
        radius=11,
    )
    return entry


def luxury_action(text, callback, primary=True):
    action = Button(
        text=text,
        bold=True,
        font_size="14sp",
        size_hint_y=None,
        height=dp(56),
        background_normal="",
        background_down="",
        background_color=(0, 0, 0, 0),
        color=DARK if primary else GOLD,
    )
    luxury_surface(
        action,
        GOLD if primary else (0.11, 0.095, 0.08, 1),
        None if primary else GOLD,
        radius=11,
    )
    action.bind(on_release=callback)
    return action


def luxury_page(title, subtitle):
    scroll = ScrollView(
        do_scroll_x=False,
        bar_width=dp(2),
    )

    content = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        padding=[dp(22), dp(30), dp(22), dp(30)],
        spacing=dp(10),
    )
    content.bind(minimum_height=content.setter("height"))

    content.add_widget(
        luxury_label("✦", 23, GOLD, 38)
    )
    content.add_widget(
        luxury_label("MER PLATES", 31, CREAM, 54, True)
    )
    content.add_widget(
        luxury_label("EST. 2026", 11, GOLD, 24)
    )
    content.add_widget(
        luxury_label("◆   ───────   ◆", 12, GOLD, 35)
    )
    content.add_widget(
        luxury_label(title, 20, CREAM, 64, True)
    )
    content.add_widget(
        luxury_label(subtitle, 13, GOLD, 62)
    )

    content.add_widget(
        Widget(size_hint_y=None, height=dp(8))
    )

    panel = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        padding=[dp(18), dp(22), dp(18), dp(22)],
        spacing=dp(14),
    )
    panel.bind(minimum_height=panel.setter("height"))

    luxury_surface(
        panel,
        (0.105, 0.09, 0.078, 1),
        (0.64, 0.50, 0.29, 1),
        radius=18,
    )

    content.add_widget(panel)

    content.add_widget(
        Widget(size_hint_y=None, height=dp(12))
    )
    content.add_widget(
        luxury_label(
            "THE ART OF DINING, REIMAGINED",
            10, GOLD, 40,
        )
    )

    scroll.add_widget(content)
    return scroll, panel


def luxury_screen_background(screen):
    with screen.canvas.before:
        Color(0.045, 0.040, 0.038, 1)
        background = RoundedRectangle(
            pos=screen.pos,
            size=screen.size,
        )

    screen.bind(
        pos=lambda *_: setattr(background, "pos", screen.pos),
        size=lambda *_: setattr(background, "size", screen.size),
    )


# MER PLATES - shared luxury authentication design.
# All input fields and buttons are genuine Kivy widgets.

AUTH_GOLD = (0.83, 0.66, 0.36, 1)
AUTH_CREAM = (0.98, 0.95, 0.89, 1)
AUTH_DIM = (0.82, 0.77, 0.69, 1)
AUTH_DARK = (0.08, 0.065, 0.055, 1)


def auth_panel(widget, fill, outline=None, radius=18):
    with widget.canvas.before:
        Color(*fill)
        background = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)],
        )
        border = None
        if outline is not None:
            Color(*outline)
            border = Line(
                rounded_rectangle=(
                    widget.x,
                    widget.y,
                    widget.width,
                    widget.height,
                    dp(radius),
                ),
                width=1.15,
            )

    def update(*_):
        background.pos = widget.pos
        background.size = widget.size
        if border is not None:
            border.rounded_rectangle = (
                widget.x,
                widget.y,
                widget.width,
                widget.height,
                dp(radius),
            )

    widget.bind(pos=update, size=update)


def auth_text(text, font_size, height, color=AUTH_CREAM,
              bold=False, italic=False):
    label = Label(
        text=text,
        font_size=f"{font_size}sp",
        color=color,
        bold=bold,
        italic=italic,
        size_hint_y=None,
        height=dp(height),
        halign="center",
        valign="middle",
    )
    label.bind(
        size=lambda instance, value:
            setattr(instance, "text_size", value)
    )
    return label


def auth_input(hint, password=False):
    entry = TextInput(
        hint_text=hint,
        password=password,
        multiline=False,
        size_hint_y=None,
        height=dp(52),
        background_normal="",
        background_active="",
        background_color=(0, 0, 0, 0),
        foreground_color=AUTH_CREAM,
        hint_text_color=AUTH_DIM,
        cursor_color=(0.95, 0.75, 0.35, 1),
        cursor_blink=True,
        selection_color=(0.83, 0.66, 0.36, 0.4),
        padding=[dp(15), dp(14), dp(15), dp(10)],
        font_size="15sp",
        write_tab=False,
    )
    # Keep TextInput's own canvas free for its native cursor.
    entry.background_color = (0.18, 0.16, 0.145, 0.96)
    entry.background_normal = ""
    entry.background_active = ""


    return entry


def auth_button(text, callback, primary=True):
    widget = Button(
        text=text,
        font_size="14sp",
        bold=True,
        color=AUTH_DARK if primary else AUTH_CREAM,
        size_hint_y=None,
        height=dp(52),
        background_normal="",
        background_down="",
        background_color=(0, 0, 0, 0),
    )
    auth_panel(
        widget,
        fill=AUTH_GOLD if primary else (0.08, 0.065, 0.055, 0.96),
        outline=None if primary else AUTH_GOLD,
        radius=11,
    )
    widget.bind(on_release=callback)
    return widget


def auth_page(title, subtitle, card_title):
    # The photograph and dark overlay are separate from the controls.
    # This is NOT a screenshot of a form.
    root = FloatLayout()

    background = Image(
        source=str(
            Path(__file__).resolve().parent
            / "assets" / "images" / "fine_dining.png"
        ),
        fit_mode="cover",
        size_hint=(1, 1),
    )
    root.add_widget(background)

    with root.canvas:
        Color(0.015, 0.012, 0.010, 0.76)
        shade = Rectangle(pos=root.pos, size=root.size)

    root.bind(
        pos=lambda *_: setattr(shade, "pos", root.pos),
        size=lambda *_: setattr(shade, "size", root.size),
    )

    scroll = ScrollView(
        size_hint=(1, 1),
        do_scroll_x=False,
        bar_width=dp(2),
    )

    content = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        padding=[dp(22), dp(20), dp(22), dp(24)],
        spacing=dp(7),
    )
    content.bind(
        minimum_height=content.setter("height")
    )

    logo = Image(
        source=str(
            Path(__file__).resolve().parent
            / "assets" / "images" / "logo.png"
        ),
        size_hint_y=None,
        height=dp(165),
        fit_mode="contain",
    )
    content.add_widget(logo)

    # Draw the divider instead of using unsupported font symbols.
    divider = Widget(
        size_hint_y=None,
        height=dp(15),
    )
    with divider.canvas:
        Color(*AUTH_GOLD)
        line = Line(points=[0, 0, 0, 0], width=1.0)

    def update_divider(*_):
        mid = divider.center_y
        line.points = [
            divider.x + divider.width * 0.18, mid,
            divider.x + divider.width * 0.82, mid,
        ]

    divider.bind(pos=update_divider, size=update_divider)
    content.add_widget(divider)

    content.add_widget(
        auth_text(title, 23, 48, AUTH_CREAM, italic=True)
    )
    content.add_widget(
        auth_text(subtitle, 13, 52, AUTH_CREAM)
    )

    content.add_widget(
        Widget(size_hint_y=None, height=dp(9))
    )

    card = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        padding=[dp(17), dp(20), dp(17), dp(20)],
        spacing=dp(12),
    )
    card.bind(minimum_height=card.setter("height"))

    auth_panel(
        card,
        fill=(0.09, 0.075, 0.062, 0.95),
        outline=AUTH_GOLD,
        radius=20,
    )

    card.add_widget(
        auth_text(card_title, 19, 40, AUTH_CREAM, bold=True)
    )

    content.add_widget(card)

    content.add_widget(
        Widget(size_hint_y=None, height=dp(12))
    )
    content.add_widget(
        auth_text(
            "THE ART OF DINING, REIMAGINED",
            10, 32, AUTH_GOLD,
        )
    )

    scroll.add_widget(content)
    root.add_widget(scroll)

    return root, card


class AuthScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root, card = auth_page(
            "A Seat at Something Special.",
            "Discover beautiful places.\n"
            "Reserve unforgettable moments.",
            "WELCOME BACK",
        )

        card.add_widget(
            auth_text(
                "Your table awaits.",
                13, 25, AUTH_GOLD, italic=True,
            )
        )

        self.email = auth_input("Email address")
        self.email.input_type = "mail"
        card.add_widget(self.email)

        self.password = auth_input(
            "Password", password=True
        )
        card.add_widget(self.password)

        card.add_widget(
            auth_button("SIGN IN", self.login)
        )
        card.add_widget(
            auth_button(
                "CREATE AN ACCOUNT",
                self.register,
                primary=False,
            )
        )

        self.add_widget(root)

    def login(self, instance):
        if session_guard.busy:
            message(
                "Please wait",
                "An operation is still running."
            )
            return

        email = self.email.text.strip()
        password = self.password.text

        if not email or not password:
            message("Missing information", "Enter your email and password.")
            return
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            message(
                "Invalid email address",
                "Please enter a valid email address, such as name@example.com."
            )
            return
        def work():
            try:
                cloud.login(email, password)
                Clock.schedule_once(lambda dt: self.success())
            except Exception as error:
                text = str(error)
                Clock.schedule_once(
                    lambda dt: message("Login failed", text)
                )

        start_request(work, Clock)

    def success(self):
        def work():
            try:
                restaurants = cloud.get_restaurants()
                Clock.schedule_once(
                    lambda dt: self.finish_login(restaurants)
                )
            except Exception as error:
                print("Restaurant loading failed:", error)
                Clock.schedule_once(
                    lambda dt: self.finish_login([])
                )

        start_request(work, Clock)

    def finish_login(self, restaurants):
        self.email.text = ""
        self.password.text = ""
        from app import RESTAURANTS

        by_name = {
            restaurant["name"]: restaurant
            for restaurant in restaurants
        }

        for restaurant in RESTAURANTS:
            cloud_restaurant = by_name.get(restaurant["name"])
            if cloud_restaurant:
                restaurant["id"] = cloud_restaurant["id"]

        message("Welcome", "You are now logged in to MER PLATES.")
        App.get_running_app().manager.current = "discover"

    def register(self, instance):
        if session_guard.busy:
            message(
                "Please wait",
                "An operation is still running."
            )
            return

        App.get_running_app().manager.current = "register"



class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root, card = auth_page(
            "Join the Experience.",
            "Create your account to reserve\n"
            "extraordinary tables.",
            "CREATE YOUR ACCOUNT",
        )

        self.full_name_input = auth_input("Full name")
        card.add_widget(self.full_name_input)

        self.email = auth_input("Email address")
        self.email.input_type = "mail"
        card.add_widget(self.email)

        self.password = auth_input(
            "Password (at least 6 characters)",
            password=True,
        )
        card.add_widget(self.password)

        card.add_widget(
            auth_button("CREATE ACCOUNT", self.register)
        )
        card.add_widget(
            auth_button(
                "BACK TO SIGN IN",
                self.back,
                primary=False,
            )
        )

        self.add_widget(root)

    def register(self, instance):
        if session_guard.busy:
            message(
                "Please wait",
                "An operation is still running."
            )
            return

        name = self.full_name_input.text.strip()
        email = self.email.text.strip()
        password = self.password.text

        if not name or not email or len(password) < 6:
            message(
                "Check your details",
                "Enter your name, email and a password of at least 6 characters.",
            )
            return
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            message(
                "Invalid email address",
                "Please enter a valid email address, such as name@example.com."
            )
            return
        def work():
            try:
                cloud.register(email, password, name)
                Clock.schedule_once(lambda dt: self.success())
            except Exception as error:
                text = str(error)
                Clock.schedule_once(
                    lambda dt: message("Registration failed", text)
                )

        start_request(work, Clock)

    def success(self):
        self.full_name_input.text = ""
        self.email.text = ""
        self.password.text = ""
        message(
            "Registration successful",
            "Check your email for a confirmation link, then log in.",
        )
        App.get_running_app().manager.current = "login"

    def back(self, instance):
        App.get_running_app().manager.current = "login"
