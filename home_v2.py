
from datetime import datetime
from pathlib import Path
from threading import Thread

from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Line, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import Screen

from cloud import cloud, CloudError
from gold_navigation import GoldNavigation
from mer_design import (
    BLACK, SURFACE, SURFACE_LIGHT,
    GOLD, WHITE, MUTED, IMAGE_DIR
)


# ==========================================
# DESIGN HELPERS
# ==========================================

def panel(widget, fill=SURFACE, radius=16, outline=False):
    with widget.canvas.before:
        Color(*fill)
        bg = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)]
        )

        border = None
        if outline:
            Color(GOLD[0], GOLD[1], GOLD[2], 0.58)
            border = Line(
                rounded_rectangle=(
                    widget.x,
                    widget.y,
                    widget.width,
                    widget.height,
                    dp(radius)
                ),
                width=1
            )

    def update(*_):
        bg.pos = widget.pos
        bg.size = widget.size

        if border is not None:
            border.rounded_rectangle = (
                widget.x,
                widget.y,
                widget.width,
                widget.height,
                dp(radius)
            )

    widget.bind(pos=update, size=update)
    return widget


def label(
    value,
    size=14,
    color=WHITE,
    height=32,
    bold=False,
    align="left"
):
    result = Label(
        text=str(value),
        font_size=f"{size}sp",
        color=color,
        bold=bold,
        halign=align,
        valign="middle",
        size_hint_y=None,
        height=dp(height),
        shorten=False
    )

    result.bind(
        width=lambda obj, width: setattr(
            obj,
            "text_size",
            (max(0, width - dp(4)), None)
        )
    )

    return result


def action(title, callback, primary=True, height=48):
    btn = Button(
        text=title,
        font_size="13sp",
        bold=True,
        color=BLACK if primary else GOLD,
        background_normal="",
        background_down="",
        background_color=(0, 0, 0, 0),
        size_hint_y=None,
        height=dp(height)
    )

    panel(
        btn,
        GOLD if primary else SURFACE_LIGHT,
        12,
        outline=not primary
    )

    btn.bind(on_release=callback)
    return btn


def picture(filename, height):
    path = Path(IMAGE_DIR) / filename

    if path.is_file():
        return Image(
            source=str(path),
            fit_mode="cover",
            size_hint_y=None,
            height=dp(height)
        )

    return label(
        "MER PLATES",
        18,
        GOLD,
        height,
        True,
        "center"
    )


# ==========================================
# HOME SCREEN
# ==========================================

class HomeV2Screen(Screen):

    def __init__(self, restaurants, **kwargs):
        super().__init__(**kwargs)

        self.restaurants = restaurants or []
        self._load_sequence = 0

        root = BoxLayout(orientation="vertical")
        panel(root, BLACK, 0)

        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=0
        )

        content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[
                dp(18), dp(14),
                dp(18), dp(24)
            ],
            spacing=dp(14)
        )

        content.bind(
            minimum_height=content.setter("height")
        )

        # ----------------------------------
        # BRANDING
        # ----------------------------------

        brand = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(68),
            spacing=0
        )

        brand.add_widget(
            label(
                "MER PLATES",
                29,
                GOLD,
                43,
                True,
                "center"
            )
        )

        brand.add_widget(
            label(
                "R E S T A U R A N T   B O O K I N G",
                10,
                MUTED,
                21,
                align="center"
            )
        )

        content.add_widget(brand)

        self.greeting = label(
            "",
            25,
            WHITE,
            41,
            True
        )

        content.add_widget(self.greeting)

        content.add_widget(
            label(
                "Dine, Reserve, and Create\n"
                "Memorable Moments.",
                21,
                GOLD,
                66,
                True
            )
        )

        # ----------------------------------
        # HERO PHOTOGRAPH
        # ----------------------------------

        hero = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(202),
            padding=dp(2)
        )

        panel(hero, GOLD, 16)

        hero.add_widget(
            picture("fine_dining.png", 198)
        )

        content.add_widget(hero)

        content.add_widget(
            label(
                "Exceptional dining experiences, "
                "thoughtfully selected for you.",
                13,
                MUTED,
                47
            )
        )

        content.add_widget(
            action(
                "RESERVE A TABLE",
                self.open_explore,
                True,
                52
            )
        )

        # ----------------------------------
        # DINING CONCIERGE
        # ----------------------------------

        content.add_widget(
            self.heading("YOUR DINING CONCIERGE")
        )

        shortcuts = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(91),
            spacing=dp(8)
        )

        shortcuts.add_widget(
            self.shortcut(
                "DINE IN",
                self.open_explore
            )
        )

        shortcuts.add_widget(
            self.shortcut(
                "MY\nBOOKINGS",
                self.open_bookings
            )
        )

        shortcuts.add_widget(
            self.shortcut(
                "DISCOVER",
                self.open_explore
            )
        )

        shortcuts.add_widget(
            self.shortcut(
                "PROFILE",
                self.open_profile
            )
        )

        content.add_widget(shortcuts)

        # ----------------------------------
        # YOUR NEXT BOOKING
        # ----------------------------------

        content.add_widget(
            self.heading("YOUR NEXT BOOKING")
        )

        booking_card = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(166),
            padding=dp(15),
            spacing=dp(7)
        )

        panel(booking_card, SURFACE, 17, True)

        self.booking_title = label(
            "CHECKING RESERVATIONS",
            17,
            GOLD,
            35,
            True
        )

        self.booking_details = label(
            "Loading your upcoming dining plans...",
            13,
            WHITE,
            58
        )

        booking_card.add_widget(self.booking_title)
        booking_card.add_widget(self.booking_details)

        booking_card.add_widget(
            action(
                "VIEW MY BOOKINGS",
                self.open_bookings,
                False,
                43
            )
        )

        content.add_widget(booking_card)

        # ----------------------------------
        # CHEF'S SELECTION
        # ----------------------------------

        content.add_widget(
            self.heading("CHEF'S SELECTION")
        )

        chef = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(314),
            padding=dp(11),
            spacing=dp(8)
        )

        panel(chef, SURFACE, 17, True)

        chef.add_widget(
            picture("steakhouse.png", 145)
        )

        chef.add_widget(
            label(
                "A Curated Dining Experience",
                18,
                GOLD,
                37,
                True
            )
        )

        chef.add_widget(
            label(
                "Discover remarkable restaurants "
                "and unforgettable dining moments.",
                13,
                WHITE,
                49
            )
        )

        chef.add_widget(
            action(
                "EXPLORE HIGHLIGHTS",
                self.open_explore,
                True,
                43
            )
        )

        content.add_widget(chef)

        # ----------------------------------
        # FEATURED RESTAURANT
        # ----------------------------------

        if self.restaurants:
            featured = self.restaurants[0]

            content.add_widget(
                self.heading("HANDPICKED FOR YOU")
            )

            featured_card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(310),
                padding=dp(11),
                spacing=dp(8)
            )

            panel(
                featured_card,
                SURFACE,
                17,
                True
            )

            featured_card.add_widget(
                picture(
                    featured.get(
                        "image",
                        "fine_dining.png"
                    ),
                    145
                )
            )

            featured_card.add_widget(
                label(
                    featured.get(
                        "name",
                        "Featured Restaurant"
                    ),
                    19,
                    WHITE,
                    37,
                    True
                )
            )

            cuisine = str(
                featured.get("cuisine") or ""
            )

            location = str(
                featured.get("location") or ""
            )

            details = " | ".join(
                value
                for value in (cuisine, location)
                if value
            )

            featured_card.add_widget(
                label(
                    details,
                    12,
                    MUTED,
                    29
                )
            )

            featured_card.add_widget(
                action(
                    "VIEW RESTAURANT",
                    lambda instance, r=featured:
                        self.open_restaurant(r),
                    False,
                    43
                )
            )

            content.add_widget(featured_card)

        # ----------------------------------
        # BOTTOM NAVIGATION
        # ----------------------------------

        scroll.add_widget(content)
        root.add_widget(scroll)

        self.gold_nav = GoldNavigation(selected=0)
        root.add_widget(self.gold_nav)

        self.add_widget(root)

    # ======================================
    # REUSABLE HOME COMPONENTS
    # ======================================

    def heading(self, title):
        return label(
            title,
            17,
            GOLD,
            40,
            True
        )

    def shortcut(self, title, callback):
        btn = Button(
            text=title,
            font_size="11sp",
            bold=True,
            color=GOLD,
            halign="center",
            valign="middle",
            background_normal="",
            background_down="",
            background_color=(0, 0, 0, 0)
        )

        panel(btn, SURFACE, 13, True)

        btn.bind(
            size=lambda obj, size: setattr(
                obj,
                "text_size",
                (
                    max(0, size[0] - dp(8)),
                    size[1]
                )
            )
        )

        btn.bind(on_release=callback)
        return btn

    # ======================================
    # LIVE SUPABASE RESERVATIONS
    # ======================================

    def on_pre_enter(self, *args):
        hour = datetime.now().hour

        if hour < 12:
            self.greeting.text = "Good Morning"
        elif hour < 17:
            self.greeting.text = "Good Afternoon"
        else:
            self.greeting.text = "Good Evening"

        app = App.get_running_app()

        previous = getattr(
            app,
            "_mer_selected_tab",
            0
        )

        app._mer_previous_tab = previous
        app._mer_selected_tab = 0

        self.gold_nav.selected = 0
        self.gold_nav.animate_into_place()

        self.refresh_booking()

    def refresh_booking(self):
        self._load_sequence += 1
        sequence = self._load_sequence

        self.booking_title.text = "YOUR DINING PLANS"
        self.booking_details.text = (
            "Checking your upcoming reservations..."
        )

        if not cloud.access_token:
            self.booking_title.text = "NO ACTIVE SESSION"
            self.booking_details.text = (
                "Log in to see your reservations."
            )
            return

        Thread(
            target=self._fetch_booking,
            args=(sequence,),
            daemon=True
        ).start()

    def _fetch_booking(self, sequence):
        try:
            records = cloud.get_reservations() or []
            error = None
        except (CloudError, Exception) as exc:
            records = []
            error = str(exc)

        Clock.schedule_once(
            lambda dt: self._show_booking(
                sequence,
                records,
                error
            ),
            0
        )

    def _show_booking(self, sequence, records, error):
        if sequence != self._load_sequence:
            return

        if error:
            self.booking_title.text = "BOOKINGS UNAVAILABLE"
            self.booking_details.text = (
                "Could not load your reservations.\n"
                "Open My Bookings to try again."
            )
            return

        now = datetime.now()
        upcoming = []

        for record in records:
            try:
                booking_date = str(
                    record.get("booking_date", "")
                )

                booking_time = str(
                    record.get("booking_time", "")
                )[:5]

                when = datetime.strptime(
                    booking_date + " " + booking_time,
                    "%Y-%m-%d %H:%M"
                )

                if when >= now:
                    upcoming.append((when, record))

            except (ValueError, TypeError, AttributeError):
                continue

        if not upcoming:
            self.booking_title.text = "NO UPCOMING BOOKINGS"
            self.booking_details.text = (
                "Your next dining experience "
                "starts here.\n"
                "Explore restaurants to reserve a table."
            )
            return

        upcoming.sort(key=lambda item: item[0])
        when, booking = upcoming[0]

        restaurant_id = booking.get("restaurant_id")
        restaurant_name = "Your Restaurant"

        for restaurant in self.restaurants:
            if str(restaurant.get("id")) == str(restaurant_id):
                restaurant_name = restaurant.get(
                    "name",
                    "Your Restaurant"
                )
                break

        guests = booking.get("guests", 2)

        self.booking_title.text = restaurant_name
        self.booking_details.text = (
            when.strftime("%a, %d %b %Y")
            + " at "
            + when.strftime("%H:%M")
            + "\n"
            + str(guests)
            + (" guest" if str(guests) == "1" else " guests")
        )

    # ======================================
    # NAVIGATION
    # ======================================

    def open_explore(self, instance):
        App.get_running_app().manager.current = "explore"

    def open_bookings(self, instance):
        App.get_running_app().manager.current = "reservations"

    def open_profile(self, instance):
        App.get_running_app().manager.current = "profile"

    def open_restaurant(self, restaurant):
        manager = App.get_running_app().manager

        details = manager.get_screen(
            "restaurant_details"
        )

        details.show_restaurant(restaurant)
        details.return_screen = "discover"

        manager.current = "restaurant_details"
