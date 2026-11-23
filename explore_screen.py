
from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen

from mer_design import (
    BLACK, SURFACE, GOLD, WHITE, MUTED,
    rounded, text, button, photo
)
from gold_navigation import GoldNavigation


class ExploreScreen(Screen):

    def __init__(self, restaurants, **kwargs):
        super().__init__(**kwargs)

        self.restaurants = restaurants
        self.selected_cuisine = "All"

        root = BoxLayout(
            orientation="vertical",
            spacing=0
        )
        rounded(root, BLACK, 0)

        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=0
        )

        body = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[dp(16), dp(14), dp(16), dp(24)],
            spacing=dp(14)
        )
        body.bind(
            minimum_height=body.setter("height")
        )

        # Brand header
        body.add_widget(
            text("MER PLATES", 27, GOLD, 45, True)
        )

        body.add_widget(
            text("EXPLORE RESTAURANTS", 24, WHITE, 52, True)
        )

        body.add_widget(
            text(
                "Find your perfect dining experience",
                13, MUTED, 30
            )
        )

        # Search bar
        self.search = TextInput(
            hint_text="Search restaurant, cuisine or location",
            multiline=False,
            size_hint_y=None,
            height=dp(54),
            font_size="14sp",
            foreground_color=WHITE,
            hint_text_color=MUTED,
            cursor_color=GOLD,
            background_normal="",
            background_active="",
            background_color=SURFACE,
            padding=[dp(14), dp(15)]
        )

        self.search.bind(
            text=lambda *_: self.refresh()
        )
        body.add_widget(self.search)

        # Cuisine filters
        body.add_widget(
            text("BROWSE BY CUISINE", 19, GOLD, 42, True)
        )

        categories = ScrollView(
            do_scroll_y=False,
            size_hint_y=None,
            height=dp(123),
            bar_width=0
        )

        category_row = BoxLayout(
            orientation="horizontal",
            size_hint_x=None,
            spacing=dp(10)
        )
        category_row.bind(
            minimum_width=category_row.setter("width")
        )

        cuisine_images = {
            "All": "fine_dining.png",
            "French": "french.png",
            "Japanese": "japanese.png",
            "Mediterranean": "mediterranean.png",
            "Steakhouse": "steakhouse.png",
            "Fine Dining": "fine_dining.png"
        }

        cuisines = ["All"] + sorted({
            restaurant.get("cuisine", "")
            for restaurant in self.restaurants
            if restaurant.get("cuisine")
        })

        self.cuisine_buttons = {}

        for cuisine in cuisines:

            tile = BoxLayout(
                orientation="vertical",
                size_hint_x=None,
                width=dp(112),
                spacing=dp(5)
            )

            tile.add_widget(
                photo(
                    cuisine_images.get(
                        cuisine, "fine_dining.png"
                    ),
                    80
                )
            )

            choice = Button(
                text=cuisine.upper(),
                size_hint_y=None,
                height=dp(35),
                background_normal="",
                background_color=(
                    GOLD if cuisine == "All" else SURFACE
                ),
                color=(
                    BLACK if cuisine == "All" else WHITE
                ),
                font_size="10sp",
                bold=True
            )

            choice.bind(
                on_release=lambda instance, c=cuisine:
                    self.choose_cuisine(c)
            )

            self.cuisine_buttons[cuisine] = choice
            tile.add_widget(choice)
            category_row.add_widget(tile)

        categories.add_widget(category_row)
        body.add_widget(categories)

        # Results heading
        self.heading = text(
            "ALL RESTAURANTS",
            20, GOLD, 44, True
        )
        body.add_widget(self.heading)

        # Restaurant cards container
        self.cards = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(16)
        )
        self.cards.bind(
            minimum_height=self.cards.setter("height")
        )
        body.add_widget(self.cards)

        scroll.add_widget(body)
        root.add_widget(scroll)

        # Bottom navigation
        self.gold_nav = GoldNavigation(selected=1)
        root.add_widget(self.gold_nav)

        self.add_widget(root)

        # Show all restaurants initially
        self.refresh()

    def on_pre_enter(self, *args):
        app = App.get_running_app()

        previous = getattr(
            app, "_mer_selected_tab", 1
        )
        app._mer_previous_tab = previous
        app._mer_selected_tab = 1

        self.gold_nav.selected = 1
        self.gold_nav.animate_into_place()

    def choose_cuisine(self, cuisine):
        self.selected_cuisine = cuisine

        for name, widget in self.cuisine_buttons.items():
            selected = name == cuisine

            widget.background_color = (
                GOLD if selected else SURFACE
            )
            widget.color = (
                BLACK if selected else WHITE
            )

        self.refresh()

    def refresh(self):
        query = self.search.text.strip().lower()

        results = []

        for restaurant in self.restaurants:

            cuisine = str(
                restaurant.get("cuisine", "")
            )

            searchable = " ".join([
                str(restaurant.get("name", "")),
                cuisine,
                str(restaurant.get("location", ""))
            ]).lower()

            cuisine_matches = (
                self.selected_cuisine == "All"
                or cuisine == self.selected_cuisine
            )

            search_matches = query in searchable

            if cuisine_matches and search_matches:
                results.append(restaurant)

        self.cards.clear_widgets()

        self.heading.text = (
            f"RESTAURANTS FOUND ({len(results)})"
        )

        # Empty search result
        if not results:
            self.cards.add_widget(
                text(
                    "No restaurants found. "
                    "Try another search or cuisine.",
                    14, MUTED, 90
                )
            )
            return

        # Build restaurant cards
        for restaurant in results:

            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(370),
                padding=dp(10),
                spacing=dp(8)
            )
            rounded(card, SURFACE, 18)

            # Restaurant photograph
            card.add_widget(
                photo(
                    restaurant.get(
                        "image", "fine_dining.png"
                    ),
                    170
                )
            )

            # Restaurant name
            card.add_widget(
                text(
                    restaurant.get(
                        "name", "Restaurant"
                    ),
                    20, WHITE, 40, True
                )
            )

            # Cuisine and location
            card.add_widget(
                text(
                    str(restaurant.get("cuisine", ""))
                    + "  •  "
                    + str(restaurant.get("location", "")),
                    12, MUTED, 35
                )
            )

            # Rating
            card.add_widget(
                text(
                    "★  "
                    + str(restaurant.get("rating", "—"))
                    + "  |  PREMIUM DINING",
                    13, GOLD, 30, True
                )
            )

            # Booking button
            card.add_widget(
                button(
                    "VIEW DETAILS & BOOK",
                    lambda instance, r=restaurant:
                        self.open_restaurant(r),
                    primary=True,
                    height=48
                )
            )

            self.cards.add_widget(card)

    def open_restaurant(self, restaurant):
        manager = App.get_running_app().manager

        details = manager.get_screen(
            "restaurant_details"
        )

        details.show_restaurant(restaurant)
        details.return_screen = "explore"

        manager.current = "restaurant_details"
