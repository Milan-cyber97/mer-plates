from datetime import date

from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner

from mer_design import (
    BLACK, SURFACE, GOLD, WHITE, MUTED,
    rounded, text, button, photo
)


def build_booking_ui(screen, restaurants, times):
    """Build the new UI without changing reservation logic."""

    screen.selected_restaurant = restaurants[0]
    screen.selected_table = None
    screen.selected_table_details = None

    root = BoxLayout(
        orientation="vertical",
        spacing=0,
    )
    rounded(root, BLACK, 0)

    header = BoxLayout(
        orientation="horizontal",
        size_hint_y=None,
        height=dp(70),
        padding=[dp(16), dp(8)],
        spacing=dp(12),
    )

    back = button("‹ BACK", screen.go_back, height=50)
    back.size_hint_x = None
    back.width = dp(95)

    header.add_widget(back)
    header.add_widget(
        text("BOOK A TABLE", 21, GOLD, 50, True)
    )
    root.add_widget(header)

    scroll = ScrollView(
        do_scroll_x=False,
        bar_width=0,
    )

    content = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        spacing=dp(13),
        padding=[dp(16), dp(10), dp(16), dp(24)],
    )
    content.bind(
        minimum_height=content.setter("height")
    )

    screen.booking_photo = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        height=dp(170),
    )
    screen.booking_photo.add_widget(
        photo(
            screen.selected_restaurant.get(
                "image", "fine_dining.png"
            ),
            170,
        )
    )
    content.add_widget(screen.booking_photo)

    screen.restaurant_label = text(
        screen.selected_restaurant["name"],
        25, WHITE, 52, True,
    )
    content.add_widget(screen.restaurant_label)

    content.add_widget(
        text(
            "Choose your date, time and table",
            13, MUTED, 30,
        )
    )

    def field_label(title):
        content.add_widget(
            text(title, 12, GOLD, 28, True)
        )

    def input_field(value="", hint=""):
        widget = TextInput(
            text=value,
            hint_text=hint,
            multiline=False,
            size_hint_y=None,
            height=dp(54),
            background_normal="",
            background_active="",
            background_color=SURFACE,
            foreground_color=WHITE,
            hint_text_color=MUTED,
            cursor_color=GOLD,
            font_size="15sp",
            padding=[dp(14), dp(15)],
        )
        return widget

    field_label("YOUR NAME")
    screen.name_input = input_field(
        hint="Name for your reservation"
    )
    content.add_widget(screen.name_input)

    field_label("PHONE NUMBER")
    screen.phone_input = input_field(
        hint="e.g. +447123456789"
    )
    screen.phone_input.input_filter = "int"
    screen.phone_input.input_filter = None
    screen.phone_input.multiline = False
    content.add_widget(screen.phone_input)

    field_label("RESERVATION DATE")
    screen.date_input = input_field(
        value=date.today().isoformat()
    )
    content.add_widget(screen.date_input)

    field_label("ARRIVAL TIME")
    screen.time_spinner = Spinner(
        text="19:00",
        values=list(times),
        size_hint_y=None,
        height=dp(54),
        background_normal="",
        background_color=SURFACE,
        color=WHITE,
        font_size="15sp",
    )
    content.add_widget(screen.time_spinner)

    field_label("NUMBER OF GUESTS")
    screen.guests_spinner = Spinner(
        text="2",
        values=[str(n) for n in range(1, 11)],
        size_hint_y=None,
        height=dp(54),
        background_normal="",
        background_color=SURFACE,
        color=WHITE,
        font_size="15sp",
    )
    content.add_widget(screen.guests_spinner)

    field_label("YOUR TABLE")
    screen.table_label = text(
        "NO TABLE SELECTED",
        14, MUTED, 40,
    )
    content.add_widget(screen.table_label)

    content.add_widget(
        button(
            "CHOOSE YOUR TABLE",
            screen.open_table_selection,
            height=54,
        )
    )

    scroll.add_widget(content)
    root.add_widget(scroll)

    footer = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        height=dp(82),
        padding=[dp(16), dp(10), dp(16), dp(12)],
    )

    footer.add_widget(
        button(
            "CONFIRM RESERVATION",
            screen.confirm,
            primary=True,
            height=56,
        )
    )

    root.add_widget(footer)
    screen.add_widget(root)


def update_booking_restaurant(screen, restaurant):
    """Refresh the new layout when a restaurant is selected."""

    screen.selected_restaurant = restaurant
    screen.selected_table = None
    screen.selected_table_details = None

    screen.restaurant_label.text = restaurant["name"]
    screen.table_label.text = "NO TABLE SELECTED"

    screen.booking_photo.clear_widgets()
    screen.booking_photo.add_widget(
        photo(
            restaurant.get("image", "fine_dining.png"),
            170,
        )
    )
