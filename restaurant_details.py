from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import Screen

from mer_design import (
    BLACK, GOLD, WHITE, MUTED,
    rounded, text, button, photo
)


class RestaurantDetailsScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.restaurant = None

        root = BoxLayout(
            orientation="vertical",
            spacing=0
        )
        rounded(root, BLACK, 0)

        header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(64),
            padding=[dp(16), dp(6)],
            spacing=dp(12)
        )

        back = button(
            "‹ BACK",
            self.go_back,
            height=48
        )
        back.size_hint_x = None
        back.width = dp(95)
        header.add_widget(back)

        header.add_widget(
            text(
                "RESTAURANT",
                15, GOLD, 48, True
            )
        )

        root.add_widget(header)

        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=0
        )

        content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(15),
            padding=[
                dp(16), dp(10),
                dp(16), dp(28)
            ]
        )

        content.bind(
            minimum_height=content.setter("height")
        )

        self.image_container = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(245)
        )
        content.add_widget(self.image_container)

        self.name_label = text(
            "", 27, WHITE, 52, True
        )
        content.add_widget(self.name_label)

        self.info_label = text(
            "", 14, GOLD, 32
        )
        content.add_widget(self.info_label)

        content.add_widget(
            text(
                "AN EXCEPTIONAL DINING EXPERIENCE",
                15, GOLD, 42, True
            )
        )

        self.description = text(
            "",
            14,
            MUTED,
            100
        )
        self.description.shorten = False
        self.description.text_size = (None, None)
        self.description.bind(
            width=lambda widget, width:
                setattr(
                    widget,
                    "text_size",
                    (width, None)
                )
        )
        content.add_widget(self.description)

        content.add_widget(
            text(
                "YOUR NEXT MEMORABLE EVENING",
                17, WHITE, 48, True
            )
        )

        content.add_widget(
            text(
                "Explore the menu or reserve your table.",
                13, MUTED, 40
            )
        )

        content.add_widget(
            button(
                "VIEW RESTAURANT MENU",
                self.open_menu,
                height=52
            )
        )

        scroll.add_widget(content)
        root.add_widget(scroll)

        footer = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(82),
            padding=[
                dp(16), dp(10),
                dp(16), dp(12)
            ]
        )

        footer.add_widget(
            button(
                "RESERVE A TABLE",
                self.reserve,
                primary=True,
                height=56
            )
        )

        root.add_widget(footer)
        self.add_widget(root)

    def show_restaurant(self, restaurant):
        self.restaurant = restaurant

        self.name_label.text = restaurant.get(
            "name", "Restaurant"
        )

        self.info_label.text = (
            restaurant.get("cuisine", "")
            + "  •  "
            + restaurant.get("location", "")
            + "  •  ★ "
            + str(restaurant.get("rating", ""))
        )

        cuisine = restaurant.get(
            "cuisine", "fine dining"
        ).lower()

        self.description.text = (
            "Discover a carefully curated "
            + cuisine
            + " experience in "
            + restaurant.get("location", "London")
            + ". Explore the restaurant's menu "
            + "and reserve a table for your visit."
        )

        self.image_container.clear_widgets()

        self.image_container.add_widget(
            photo(
                restaurant.get(
                    "image", "fine_dining.png"
                ),
                245
            )
        )

    def reserve(self, instance):
        if not self.restaurant:
            return

        manager = App.get_running_app().manager

        booking = manager.get_screen("booking")
        booking.select_restaurant(self.restaurant)

        manager.current = "booking"

    def open_menu(self, instance):
        if not self.restaurant:
            return

        manager = App.get_running_app().manager

        menu = manager.get_screen(
            "restaurant_menu"
        )

        menu.show_restaurant(self.restaurant)
        manager.current = "restaurant_menu"

    def go_back(self, instance):
        App.get_running_app().manager.current = (
            "discover"
        )
