from table_selection import TableSelectionScreen
from restaurant_menu import RestaurantMenuScreen
from auth_screens import AuthScreen, RegisterScreen

from pathlib import Path
from datetime import date, datetime

from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.floatlayout import FloatLayout
from kivy.animation import Animation

# Existing booking functions
from booking import (
    initialise_database,
    save_reservation,
    get_reservations,
    delete_reservation,
    show_message,
)
from cloud import cloud, CloudError

# ==========================================
# MER PLATES BRAND COLOURS
# ==========================================

DARK = (0.055, 0.055, 0.055, 1)
CARD = (0.12, 0.12, 0.12, 1)
GOLD = (0.79, 0.65, 0.42, 1)
CREAM = (0.96, 0.94, 0.90, 1)
MUTED = (0.68, 0.68, 0.68, 1)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "assets" / "images"

Window.clearcolor = DARK


# ==========================================
# RESTAURANTS
# ==========================================

RESTAURANTS = [
    {
        "name": "The Golden Table",
        "cuisine": "Fine Dining",
        "location": "Mayfair",
        "rating": "4.9",
        "image": "fine_dining.png",
    },
    {
        "name": "Sora London",
        "cuisine": "Japanese",
        "location": "Soho",
        "rating": "4.8",
        "image": "japanese.png",
    },
    {
        "name": "Maison Étoile",
        "cuisine": "French",
        "location": "Chelsea",
        "rating": "4.9",
        "image": "french.png",
    },
    {
        "name": "The Ember Room",
        "cuisine": "Steakhouse",
        "location": "Covent Garden",
        "rating": "4.7",
        "image": "steakhouse.png",
    },
    {
        "name": "Olive & Stone",
        "cuisine": "Mediterranean",
        "location": "Shoreditch",
        "rating": "4.8",
        "image": "mediterranean.png",
    },
]

TIMES = [
    "12:00", "12:30", "13:00", "13:30",
    "14:00", "17:00", "17:30", "18:00",
    "18:30", "19:00", "19:30", "20:00",
    "20:30", "21:00",
]


# ==========================================
# REUSABLE DESIGN FUNCTIONS
# ==========================================

def background(widget, colour, radius=16):
    with widget.canvas.before:
        Color(*colour)
        rectangle = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)],
        )

    def update(instance, value):
        rectangle.pos = instance.pos
        rectangle.size = instance.size

    widget.bind(pos=update, size=update)


def text_label(
    text,
    size=16,
    colour=CREAM,
    height=40,
    bold=False,
):
    label = Label(
        text=text,
        font_size=f"{size}sp",
        color=colour,
        bold=bold,
        size_hint_y=None,
        height=dp(height),
        halign="left",
        valign="middle",
    )

    label.bind(
        width=lambda widget, width: setattr(
            widget, "text_size", (width, None)
        )
    )

    return label


def gold_button(text, callback):
    result = Button(
        text=text,
        size_hint_y=None,
        height=dp(48),
        background_normal="",
        background_color=GOLD,
        color=DARK,
        bold=True,
        font_size="13sp",
    )
    result.bind(on_release=callback)
    return result


def page_layout():
    return BoxLayout(
        orientation="vertical",
        padding=[dp(18), dp(18), dp(18), dp(12)],
        spacing=dp(12),
    )


# ==========================================
# WELCOME SCREEN WITH ORIGINAL LOGO
# ==========================================

class WelcomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(
            orientation="vertical",
            padding=[dp(25), dp(45), dp(25), dp(45)],
            spacing=dp(15),
        )

        # Space above logo
        root.add_widget(Label())

        # Your original MER PLATES logo
        logo_path = IMAGE_DIR / "logo.png"

        if logo_path.is_file():
            root.add_widget(
                Image(
                    source=str(logo_path),
                    size_hint_y=None,
                    height=dp(280),
                    fit_mode="contain",
                )
            )
        else:
            root.add_widget(
                Label(
                    text="MER PLATES",
                    font_size="40sp",
                    bold=True,
                    color=GOLD,
                    size_hint_y=None,
                    height=dp(140),
                )
            )

        root.add_widget(
            Label(
                text="DISCOVER EXCEPTIONAL DINING",
                font_size="17sp",
                color=CREAM,
                halign="center",
                size_hint_y=None,
                height=dp(65),
            )
        )

        root.add_widget(
            Label(
                text="Experience London's finest dining",
                font_size="13sp",
                color=MUTED,
                halign="center",
                size_hint_y=None,
                height=dp(35),
            )
        )

        # Space before button
        root.add_widget(Label())

        explore_button = gold_button(
            "EXPLORE RESTAURANTS",
            self.open_discover,
        )
        explore_button.height = dp(58)

        root.add_widget(explore_button)

        root.add_widget(
            Label(
                text="CURATED DINING EXPERIENCES",
                font_size="11sp",
                color=MUTED,
                size_hint_y=None,
                height=dp(28),
            )
        )

        self.add_widget(root)

    def open_discover(self, instance):
        App.get_running_app().manager.current = "login"


# ==========================================
# DISCOVER RESTAURANTS
# ==========================================


class DiscoverScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = page_layout()

        scroll = ScrollView(do_scroll_x=False)

        content = BoxLayout(
            orientation="vertical",
            spacing=dp(20),
            size_hint_y=None,
            padding=[0, dp(8), 0, dp(24)],
        )
        content.bind(minimum_height=content.setter("height"))

        # Refined luxury home header
        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(132),
            spacing=dp(5),
            padding=[dp(52), dp(10), dp(6), dp(8)],
        )

        self.welcome = text_label(
            "WELCOME TO MER PLATES",
            12, GOLD, 27, True
        )
        header.add_widget(self.welcome)

        header.add_widget(
            text_label("YOUR TABLE AWAITS", 25, CREAM, 47, True)
        )

        header.add_widget(
            text_label(
                "Discover extraordinary dining experiences.",
                12, MUTED, 36
            )
        )

        content.add_widget(header)

        # Luxury featured dining banner
        hero = FloatLayout(
            size_hint_y=None,
            height=dp(220),
        )

        hero_image = IMAGE_DIR / "fine_dining.png"

        if hero_image.is_file():
            hero.add_widget(
                Image(
                    source=str(hero_image),
                    size_hint=(1, 1),
                    fit_mode="cover",
                )
            )

        hero_shade = BoxLayout(
            size_hint=(1, 1),
        )
        with hero_shade.canvas.before:
            Color(0.02, 0.02, 0.02, 0.70)
            shade_rect = RoundedRectangle(
                pos=hero_shade.pos,
                size=hero_shade.size,
                radius=[dp(12)],
            )

        def update_hero_shade(*args):
            shade_rect.pos = hero_shade.pos
            shade_rect.size = hero_shade.size

        hero_shade.bind(
            pos=update_hero_shade,
            size=update_hero_shade,
        )
        hero.add_widget(hero_shade)

        hero_text = BoxLayout(
            orientation="vertical",
            padding=[dp(20), dp(45), dp(20), dp(22)],
            spacing=dp(8),
            size_hint=(1, 1),
        )

        hero_text.add_widget(
            text_label("THE MER PLATES EDIT", 12, GOLD, 28, True)
        )
        hero_text.add_widget(
            text_label("AN EVENING TO REMEMBER", 21, CREAM, 58, True)
        )
        hero_text.add_widget(
            text_label(
                "Exceptional restaurants. Unforgettable moments.",
                12, CREAM, 42
            )
        )

        hero.add_widget(hero_text)
        content.add_widget(hero)

        # Quick dashboard actions
        actions = BoxLayout(
            size_hint_y=None,
            height=dp(50),
            spacing=dp(10),
        )
        actions.add_widget(
            gold_button(
                "MY BOOKINGS",
                self.open_reservations,
            )
        )
        actions.add_widget(
            gold_button(
                "EXPLORE",
                lambda instance: setattr(self.search, "focus", True),
            )
        )
        content.add_widget(actions)

        content.add_widget(
            text_label("FIND YOUR NEXT TABLE", 17, GOLD, 36, True)
        )

        self.search = TextInput(
            hint_text="Search restaurants, cuisine or location...",
            multiline=False,
            size_hint_y=None,
            height=dp(56),
            background_normal="",
            background_active="",
            background_color=CARD,
            foreground_color=CREAM,
            hint_text_color=MUTED,
            padding=[dp(12), dp(12)],
        )
        self.search.bind(text=self.filter_restaurants)
        content.add_widget(self.search)

        content.add_widget(
            text_label("EXPLORE BY CUISINE", 16, GOLD, 34, True)
        )

        # Horizontally scrolling cuisine filters
        cuisine_scroll = ScrollView(
            do_scroll_y=False,
            size_hint_y=None,
            height=dp(48),
            bar_width=0,
        )

        cuisine_row = BoxLayout(
            orientation="horizontal",
            spacing=dp(8),
            size_hint_x=None,
        )
        cuisine_row.bind(
            minimum_width=cuisine_row.setter("width")
        )

        self.active_cuisine = "All"

        cuisines = ["All"] + sorted({
            r["cuisine"] for r in RESTAURANTS
        })

        for cuisine in cuisines:
            btn = Button(
                text=cuisine.upper(),
                size_hint=(None, None),
                width=dp(max(85, len(cuisine) * 11 + 24)),
                height=dp(42),
                background_normal="",
                background_color=GOLD if cuisine == "All" else CARD,
                color=(0, 0, 0, 1) if cuisine == "All" else CREAM,
                font_size=dp(12),
                bold=True,
            )
            btn.bind(
                on_release=lambda instance, c=cuisine:
                    self.select_cuisine(c)
            )
            cuisine_row.add_widget(btn)

        self.cuisine_row = cuisine_row
        cuisine_scroll.add_widget(cuisine_row)
        content.add_widget(cuisine_scroll)

        content.add_widget(
            text_label("DINING FOR EVERY OCCASION", 16, GOLD, 36, True)
        )

        occasions = BoxLayout(
            orientation="horizontal",
            spacing=dp(10),
            size_hint_y=None,
            height=dp(70),
        )

        for title, cuisine in [
            ("DATE NIGHT", "French"),
            ("CELEBRATIONS", "Fine Dining"),
        ]:
            button = Button(
                text=title,
                background_normal="",
                background_color=CARD,
                color=GOLD,
                font_size=dp(12),
                bold=True,
            )
            button.bind(
                on_release=lambda instance, c=cuisine:
                    self.select_cuisine(c)
            )
            occasions.add_widget(button)

        content.add_widget(occasions)

        self.results_heading = text_label(
            "CURATED RESTAURANTS", 17, GOLD, 36, True
        )
        content.add_widget(self.results_heading)

        self.cards = BoxLayout(
            orientation="vertical",
            spacing=dp(16),
            size_hint_y=None,
            padding=[0, 0, 0, dp(16)],
        )
        self.cards.bind(
            minimum_height=self.cards.setter("height")
        )
        content.add_widget(self.cards)

        scroll.add_widget(content)
        root.add_widget(scroll)

        self.add_widget(root)
        self.setup_side_menu()

        self.display_restaurants(RESTAURANTS)

    def on_pre_enter(self, *args):
        from cloud import cloud

        user = cloud.user or {}
        metadata = user.get("user_metadata") or {}
        full_name = metadata.get("full_name", "")
        first_name = full_name.split()[0] if full_name else "GUEST"

        self.welcome.text = f"WELCOME, {first_name.upper()}"
        self.filter_restaurants(None, self.search.text)

    def select_cuisine(self, cuisine):
        self.active_cuisine = cuisine

        for button in self.cuisine_row.children:
            selected = (
                button.text.lower() == cuisine.lower()
            )
            button.background_color = GOLD if selected else CARD
            button.color = (0, 0, 0, 1) if selected else CREAM

        self.filter_restaurants(None, self.search.text)

    def display_restaurants(self, restaurants):
        self.cards.clear_widgets()

        self.results_heading.text = (
            f"CURATED RESTAURANTS  •  {len(restaurants)}"
        )

        if not restaurants:
            self.cards.add_widget(
                text_label(
                    "No restaurants match your search.",
                    14, MUTED, 75
                )
            )
            return

        for restaurant in restaurants:
            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(430),
                spacing=dp(8),
                padding=[dp(3), dp(3), dp(3), dp(8)],
            )

            with card.canvas.before:
                Color(*CARD)
                card_bg = RoundedRectangle(
                    pos=card.pos,
                    size=card.size,
                    radius=[dp(16)],
                )

            def update_card_bg(widget, *args, rect=card_bg):
                rect.pos = widget.pos
                rect.size = widget.size

            card.bind(
                pos=update_card_bg,
                size=update_card_bg,
            )

            image_path = IMAGE_DIR / restaurant["image"]

            if image_path.is_file():
                card.add_widget(
                    Image(
                        source=str(image_path),
                        size_hint_y=None,
                        height=dp(205),
                        fit_mode="cover",
                    )
                )
            else:
                card.add_widget(
                    text_label(
                        "MER PLATES",
                        18, GOLD, 185, True
                    )
                )

            info = BoxLayout(
                orientation="vertical",
                padding=[dp(18), dp(10), dp(18), dp(18)],
                spacing=dp(9),
            )

            info.add_widget(
                text_label(
                    restaurant["name"],
                    23, CREAM, 40, True
                )
            )

            info.add_widget(
                text_label(
                    f'{restaurant["cuisine"]}  •  '
                    f'{restaurant["location"]}  •  '
                    f'★ {restaurant["rating"]}',
                    12, MUTED, 28
                )
            )

            info.add_widget(
                gold_button(
                    "RESERVE A TABLE",
                    lambda instance, r=restaurant:
                        self.open_booking(r),
                )
            )

            menu_button = Button(
                text="VIEW FULL MENU",
                size_hint_y=None,
                height=dp(46),
                background_normal="",
                background_color=(0.20, 0.19, 0.17, 1),
                color=GOLD,
                bold=True,
                font_size="13sp",
            )
            menu_button.bind(
                on_release=lambda instance, r=restaurant:
                    self.open_menu(r)
            )
            info.add_widget(menu_button)

            card.add_widget(info)
            self.cards.add_widget(card)

    def filter_restaurants(self, instance, value):
        query = value.strip().lower()

        filtered = [
            restaurant
            for restaurant in RESTAURANTS
            if (
                self.active_cuisine == "All"
                or restaurant["cuisine"].lower()
                   == self.active_cuisine.lower()
            )
            and query in (
                restaurant["name"] + " "
                + restaurant["cuisine"] + " "
                + restaurant["location"]
            ).lower()
        ]

        self.display_restaurants(filtered)

    def open_menu(self, restaurant):
        manager = App.get_running_app().manager
        screen = manager.get_screen("restaurant_menu")
        manager.current = "restaurant_menu"
        screen.show_restaurant(restaurant)

    def open_booking(self, restaurant):
        app = App.get_running_app()
        booking_screen = app.manager.get_screen("booking")
        booking_screen.select_restaurant(restaurant)
        app.manager.current = "booking"

    def open_reservations(self, instance):
        App.get_running_app().manager.current = "reservations"


# ==========================================
# BOOK A TABLE
# ==========================================


    def setup_side_menu(self):
        """Create a sliding menu over the discovery screen."""
        self.side_menu_open = False

        self.menu_overlay = FloatLayout(
            size_hint=(1, 1),
            opacity=0,
            disabled=True,
        )

        with self.menu_overlay.canvas.before:
            Color(0, 0, 0, 0.70)
            self.overlay_bg = RoundedRectangle(
                pos=self.menu_overlay.pos,
                size=self.menu_overlay.size,
            )

        def update_overlay(*args):
            self.overlay_bg.pos = self.menu_overlay.pos
            self.overlay_bg.size = self.menu_overlay.size

        self.menu_overlay.bind(
            pos=update_overlay,
            size=update_overlay,
        )

        self.menu_panel = BoxLayout(
            orientation="vertical",
            size_hint=(None, 1),
            width=dp(285),
            padding=[dp(20), dp(45), dp(20), dp(25)],
            spacing=dp(12),
        )

        with self.menu_panel.canvas.before:
            Color(0.075, 0.068, 0.06, 1)
            self.menu_bg = RoundedRectangle(
                pos=self.menu_panel.pos,
                size=self.menu_panel.size,
            )

        def update_panel(*args):
            self.menu_bg.pos = self.menu_panel.pos
            self.menu_bg.size = self.menu_panel.size

        self.menu_panel.bind(
            pos=update_panel,
            size=update_panel,
        )

        self.menu_panel.add_widget(
            Label(
                text="MER PLATES",
                color=GOLD,
                font_size="23sp",
                bold=True,
                size_hint_y=None,
                height=dp(65),
            )
        )

        options = [
            ("Home", "discover"),
            ("Explore Restaurants", "discover"),
            ("My Reservations", "reservations"),
        ]

        for title, destination in options:
            btn = Button(
                text=title,
                size_hint_y=None,
                height=dp(52),
                background_normal="",
                background_color=(0.16, 0.14, 0.11, 1),
                color=CREAM,
                font_size="16sp",
            )
            btn.bind(
                on_release=lambda instance, screen=destination:
                    self.menu_navigate(screen)
            )
            self.menu_panel.add_widget(btn)

        self.menu_panel.add_widget(
            Label(size_hint_y=1)
        )

        logout_button = Button(
            text="Log Out",
            size_hint_y=None,
            height=dp(54),
            background_normal="",
            background_color=(0.35, 0.13, 0.12, 1),
            color=CREAM,
            font_size="16sp",
            bold=True,
        )
        logout_button.bind(on_release=self.menu_logout)
        self.menu_panel.add_widget(logout_button)

        self.menu_overlay.add_widget(self.menu_panel)
        self.add_widget(self.menu_overlay)

        self.menu_panel.x = -dp(285)

        self.menu_toggle = Button(
            text="☰",
            size_hint=(None, None),
            size=(dp(55), dp(55)),
            pos_hint={"x": 0, "top": 1},
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=GOLD,
            font_size="30sp",
        )
        self.menu_toggle.bind(
            on_release=lambda instance: self.toggle_side_menu()
        )
        self.add_widget(self.menu_toggle)

    def toggle_side_menu(self):
        self.side_menu_open = not self.side_menu_open

        if self.side_menu_open:
            self.menu_overlay.disabled = False
            self.menu_overlay.opacity = 1
            self.menu_toggle.opacity = 0
            self.menu_toggle.disabled = True

            Animation.cancel_all(self.menu_panel, "x")
            Animation(
                x=0,
                duration=0.22,
                t="out_quad",
            ).start(self.menu_panel)
        else:
            Animation.cancel_all(self.menu_panel, "x")
            Animation(
                x=-self.menu_panel.width,
                duration=0.22,
                t="out_quad",
            ).start(self.menu_panel)

            self.menu_overlay.opacity = 0
            self.menu_overlay.disabled = True
            self.menu_toggle.opacity = 1
            self.menu_toggle.disabled = False

    def menu_navigate(self, destination):
        if self.side_menu_open:
            self.toggle_side_menu()

        App.get_running_app().manager.current = destination

    def menu_logout(self, instance):
        cloud.logout()

        if self.side_menu_open:
            self.toggle_side_menu()

        app = App.get_running_app()
        app.manager.current = "login"

class BookingScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.selected_restaurant = RESTAURANTS[0]

        root = page_layout()

        root.add_widget(
            text_label(
                "RESERVE YOUR TABLE",
                25,
                GOLD,
                55,
                True,
            )
        )

        root.add_widget(
            text_label("RESTAURANT", 13, MUTED, 26)
        )

        self.restaurant_label = text_label(
            self.selected_restaurant["name"],
            20,
            CREAM,
            48,
            True,
        )
        root.add_widget(self.restaurant_label)

        scroll = ScrollView(do_scroll_x=False)

        form = BoxLayout(
            orientation="vertical",
            spacing=dp(14),
            size_hint_y=None,
            padding=[dp(4), dp(12), dp(4), dp(28)],
        )
        form.bind(
            minimum_height=form.setter("height")
        )

        form.add_widget(
            text_label("YOUR NAME", 13, MUTED, 26)
        )

        self.name_input = TextInput(
            hint_text="Enter your name",
            multiline=False,
            size_hint_y=None,
            height=dp(56),
            background_normal="",
            background_active="",
            background_color=CARD,
            foreground_color=CREAM,
            hint_text_color=MUTED,
            padding=[dp(12), dp(12)],
        )
        form.add_widget(self.name_input)

        form.add_widget(
            text_label(
                "DATE (YYYY-MM-DD)",
                13,
                MUTED,
                26,
            )
        )

        self.date_input = TextInput(
            text=date.today().isoformat(),
            multiline=False,
            size_hint_y=None,
            height=dp(56),
            background_normal="",
            background_active="",
            background_color=CARD,
            foreground_color=CREAM,
            padding=[dp(12), dp(12)],
        )
        form.add_widget(self.date_input)

        form.add_widget(
            text_label("TIME", 13, MUTED, 26)
        )

        self.time_spinner = Spinner(
            text="19:00",
            values=TIMES,
            size_hint_y=None,
            height=dp(56),
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        form.add_widget(self.time_spinner)

        form.add_widget(
            text_label(
                "NUMBER OF GUESTS",
                13,
                MUTED,
                26,
            )
        )

        self.guests_spinner = Spinner(
            text="2",
            values=[str(n) for n in range(1, 11)],
            size_hint_y=None,
            height=dp(56),
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        form.add_widget(self.guests_spinner)

        self.selected_table = None
        self.selected_table_details = None

        self.table_label = text_label(
            "NO TABLE SELECTED",
            14, GOLD, 42
        )
        form.add_widget(self.table_label)

        form.add_widget(
            gold_button(
                "CHOOSE YOUR TABLE",
                self.open_table_selection,
            )
        )

        form.add_widget(
            gold_button(
                "CONFIRM RESERVATION",
                self.confirm,
            )
        )

        scroll.add_widget(form)
        root.add_widget(scroll)

        root.add_widget(
            gold_button(
                "BACK TO RESTAURANTS",
                self.go_back,
            )
        )

        self.add_widget(root)

    def open_table_selection(self, instance):
        restaurant = self.selected_restaurant
        guests = int(self.guests_spinner.text)
        date_text = self.date_input.text.strip()
        time_text = self.time_spinner.text

        try:
            selected_date = date.fromisoformat(date_text)
        except ValueError:
            show_message("Invalid date", "Use YYYY-MM-DD format.")
            return

        if selected_date < date.today():
            show_message("Invalid date", "Choose a future date.")
            return

        if time_text not in TIMES:
            show_message("Invalid time", "Choose a valid time.")
            return

        if (
            selected_date == date.today()
            and time_text <= datetime.now().strftime("%H:%M")
        ):
            show_message("Invalid time", "Choose a future time.")
            return

        if restaurant.get("id") is None:
            show_message(
                "Restaurant unavailable",
                "Please log in again.",
            )
            return

        self.selected_table = None
        self.selected_table_details = None
        self.table_label.text = "NO TABLE SELECTED"

        screen = App.get_running_app().manager.get_screen(
            "table_selection"
        )
        screen.show_restaurant(
            restaurant, guests, date_text, time_text
        )
        App.get_running_app().manager.current = "table_selection"

    def select_restaurant(self, restaurant):
        self.selected_restaurant = restaurant
        self.selected_table = None
        self.selected_table_details = None
        self.restaurant_label.text = restaurant["name"]
        self.table_label.text = "NO TABLE SELECTED"

    def confirm(self, instance):
        name = self.name_input.text.strip()
        date_text = self.date_input.text.strip()
        selected_time = self.time_spinner.text

        if not name:
            show_message(
                "Missing information",
                "Please enter your name.",
            )
            return

        try:
            selected_date = date.fromisoformat(date_text)
        except ValueError:
            show_message(
                "Invalid date",
                "Use YYYY-MM-DD format.",
            )
            return

        if selected_date < date.today():
            show_message(
                "Invalid date",
                "Please choose today or a future date.",
            )
            return

        if selected_time not in TIMES:
            show_message(
                "Invalid time",
                "Please select a valid time.",
            )
            return

        if (
            selected_date == date.today()
            and selected_time <= datetime.now().strftime("%H:%M")
        ):
            show_message(
                "Invalid time",
                "Please choose a future time.",
            )
            return

        restaurant_name = self.selected_restaurant["name"]
        guests = int(self.guests_spinner.text)

        restaurant_id = self.selected_restaurant.get("id")

        if restaurant_id is None:
            show_message(
                "Restaurant unavailable",
                "Please log in again to load the restaurants.",
            )
            return

        if not self.selected_table:
            show_message(
                "Choose a table",
                "Please select an available table first.",
            )
            return

        expected_details = (
            selected_date.isoformat(),
            selected_time,
            guests,
            restaurant_id,
        )

        if self.selected_table_details != expected_details:
            self.selected_table = None
            self.selected_table_details = None
            self.table_label.text = "NO TABLE SELECTED"
            show_message(
                "Table selection expired",
                "Your booking details changed. "
                "Please choose a table again.",
            )
            return

        if int(self.selected_table["capacity"]) < guests:
            show_message(
                "Table too small",
                "Please choose a larger table.",
            )
            return

        try:
            cloud.book_restaurant_table(
                restaurant_id,
                self.selected_table["id"],
                selected_date.isoformat(),
                selected_time,
                guests,
            )
        except CloudError as error:
            show_message("Booking failed", str(error))
            return

        show_message(
            "Reservation saved",
            f"Your reservation request was saved!\n\n"
            f"{restaurant_name}\n"
            f"{selected_date} at {selected_time}\n"
            f"{guests} guest(s)\\n"
            f"Table {self.selected_table['table_number']}",
        )

        self.name_input.text = ""
        self.selected_table = None
        self.selected_table_details = None
        self.table_label.text = "NO TABLE SELECTED"

    def go_back(self, instance):
        App.get_running_app().manager.current = "discover"


# ==========================================
# MY RESERVATIONS
# ==========================================

class ReservationsScreen(Screen):

    def on_pre_enter(self, *args):
        self.clear_widgets()

        root = page_layout()

        root.add_widget(
            text_label(
                "MY RESERVATIONS",
                28,
                GOLD,
                68,
                True,
            )
        )

        scroll = ScrollView(do_scroll_x=False)

        list_layout = BoxLayout(
            orientation="vertical",
            spacing=dp(18),
            size_hint_y=None,
            padding=[dp(3), dp(12), dp(3), dp(28)],
        )
        list_layout.bind(
            minimum_height=list_layout.setter("height")
        )

        try:
            cloud_records = cloud.get_reservations()
        except CloudError as error:
            show_message("Could not load reservations", str(error))
            cloud_records = []

        restaurant_names = {
            restaurant["id"]: restaurant["name"]
            for restaurant in RESTAURANTS
            if "id" in restaurant
        }

        user_name = (
            (cloud.user or {})
            .get("user_metadata", {})
            .get("full_name", "Guest")
        )

        reservations = [
            (
                record["id"],
                restaurant_names.get(
                    record["restaurant_id"], "Restaurant"
                ),
                user_name,
                record["booking_date"],
                record["booking_time"][:5],
                record["guests"],
            )
            for record in cloud_records
        ]

        if not reservations:
            list_layout.add_widget(
                text_label(
                    "NO RESERVATIONS YET\nExplore restaurants and book your first table.",
                    15,
                    MUTED,
                    110,
                )
            )

        for record in reservations:
            (
                reservation_id,
                restaurant,
                name,
                booking_date,
                booking_time,
                guests,
            ) = record

            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(215),
                padding=dp(20),
                spacing=dp(12),
            )
            background(card, CARD)

            card.add_widget(
                text_label(
                    restaurant,
                    22,
                    GOLD,
                    44,
                    True,
                )
            )

            card.add_widget(
                text_label(
                    f"DATE  {booking_date}     TIME  {booking_time}",
                    14,
                    CREAM,
                    34,
                )
            )

            card.add_widget(
                text_label(
                    f"GUESTS  {guests}     BOOKED BY  {name}",
                    13,
                    MUTED,
                    34,
                )
            )

            cancel_button = Button(
                text="CANCEL RESERVATION",
                size_hint_y=None,
                height=dp(48),
                background_normal="",
                background_color=(0.37, 0.17, 0.18, 1),
                color=CREAM,
                bold=True,
                font_size="13sp",
            )
            cancel_button.bind(
                on_release=lambda instance, rid=reservation_id:
                    self.cancel(rid)
            )
            card.add_widget(cancel_button)

            list_layout.add_widget(card)

        scroll.add_widget(list_layout)
        root.add_widget(scroll)

        back_button = Button(
            text="BACK TO RESTAURANTS",
            size_hint_y=None,
            height=dp(50),
            background_normal="",
            background_color=CARD,
            color=GOLD,
            bold=True,
            font_size="13sp",
        )
        back_button.bind(on_release=self.go_back)
        root.add_widget(back_button)

        self.add_widget(root)

    def cancel(self, reservation_id):
        try:
            cloud.cancel_reservation(reservation_id)
        except CloudError as error:
            show_message("Cancellation failed", str(error))
            return

        self.on_pre_enter()

    def go_back(self, instance):
        App.get_running_app().manager.current = "discover"


# ==========================================
# MAIN APPLICATION
# ==========================================

class MerPlatesApp(App):

    def build(self):
        self.title = "MER PLATES"

        initialise_database()

        self.manager = ScreenManager()
        self.manager.add_widget(AuthScreen(name="login"))
        self.manager.add_widget(RegisterScreen(name="register"))

        self.manager.add_widget(
            WelcomeScreen(name="welcome")
        )

        self.manager.add_widget(
            DiscoverScreen(name="discover")
        )

        self.manager.add_widget(
            BookingScreen(name="booking")
        )

        self.manager.add_widget(
            ReservationsScreen(name="reservations")
        )

        self.manager.add_widget(
            RestaurantMenuScreen(name="restaurant_menu")
        )

        self.manager.add_widget(
            TableSelectionScreen(name="table_selection")
        )

        self.manager.current = "welcome"

        return self.manager


if __name__ == "__main__":
    MerPlatesApp().run()
