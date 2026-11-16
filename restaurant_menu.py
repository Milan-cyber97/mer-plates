from threading import Thread
from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button

from cloud import cloud

GOLD = (0.83, 0.69, 0.40, 1)
CREAM = (0.96, 0.94, 0.88, 1)
MUTED = (0.65, 0.64, 0.61, 1)
DARK = (0.06, 0.06, 0.07, 1)


class RestaurantMenuScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.restaurant = None

        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12),
        )

        self.heading = Label(
            text="RESTAURANT MENU",
            color=GOLD,
            font_size=dp(24),
            bold=True,
            size_hint_y=None,
            height=dp(65),
        )
        root.add_widget(self.heading)

        scroll = ScrollView(do_scroll_x=False)

        self.content = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None,
        )
        self.content.bind(
            minimum_height=self.content.setter("height")
        )
        scroll.add_widget(self.content)
        root.add_widget(scroll)

        buttons = BoxLayout(
            size_hint_y=None,
            height=dp(52),
            spacing=dp(8),
        )

        back = Button(
            text="BACK",
            background_normal="",
            background_color=DARK,
            color=GOLD,
        )
        back.bind(on_release=self.go_back)
        buttons.add_widget(back)

        reserve = Button(
            text="RESERVE TABLE",
            background_normal="",
            background_color=GOLD,
            color=DARK,
            bold=True,
        )
        reserve.bind(on_release=self.reserve)
        buttons.add_widget(reserve)

        root.add_widget(buttons)
        self.add_widget(root)

    def make_label(self, text, height=40, color=CREAM,
                   font_size=14, bold=False):
        label = Label(
            text=str(text),
            color=color,
            font_size=dp(font_size),
            bold=bold,
            size_hint_y=None,
            height=dp(height),
            halign="left",
            valign="middle",
            text_size=(0, None),
        )

        def resize(instance, width):
            instance.text_size = (max(1, width - dp(12)), None)

        label.bind(width=resize)
        return label

    def show_restaurant(self, restaurant):
        self.restaurant = restaurant
        self.heading.text = restaurant["name"].upper()
        self.content.clear_widgets()
        self.content.add_widget(
            self.make_label("Loading menu...", 60, GOLD)
        )

        def worker():
            try:
                items = cloud.get_menu_items(int(restaurant["id"]))
                Clock.schedule_once(
                    lambda dt: self.show_items(items), 0
                )
            except Exception as exc:
                error = str(exc)
                Clock.schedule_once(
                    lambda dt: self.show_error(error), 0
                )

        Thread(target=worker, daemon=True).start()

    def show_error(self, error):
        self.content.clear_widgets()
        self.content.add_widget(
            self.make_label("Menu error: " + error, 110, GOLD)
        )

    def show_items(self, items):
        self.content.clear_widgets()

        if not items:
            self.content.add_widget(
                self.make_label("No menu items found.", 70)
            )
            return

        for category in [
            "Starters", "Mains", "Sides", "Desserts", "Drinks"
        ]:
            dishes = [
                item for item in items
                if item.get("category") == category
                and item.get("is_available", True)
            ]

            if not dishes:
                continue

            self.content.add_widget(
                self.make_label(
                    category.upper(), 48, GOLD, 20, True
                )
            )

            for item in dishes:
                card = BoxLayout(
                    orientation="vertical",
                    size_hint_y=None,
                    height=dp(100),
                    padding=[dp(10), dp(5)],
                )

                price = "£" + format(
                    float(item["price"]), ".2f"
                )

                card.add_widget(
                    self.make_label(
                        item["name"] + "  |  " + price,
                        38, CREAM, 15, True
                    )
                )

                card.add_widget(
                    self.make_label(
                        item.get("description") or "",
                        55, MUTED, 12
                    )
                )

                self.content.add_widget(card)

    def go_back(self, instance):
        App.get_running_app().manager.current = "discover"

    def reserve(self, instance):
        if not self.restaurant:
            return

        manager = App.get_running_app().manager
        booking = manager.get_screen("booking")
        booking.select_restaurant(self.restaurant)
        manager.current = "booking"
