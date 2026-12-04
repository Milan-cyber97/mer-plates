
from session_guard import session_guard, start_request

from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.scrollview import ScrollView

from cloud import cloud

GOLD = (0.83, 0.69, 0.40, 1)
CREAM = (0.96, 0.94, 0.88, 1)
DARK = (0.06, 0.06, 0.07, 1)
CARD = (0.13, 0.13, 0.15, 1)
AVAILABLE = (0.16, 0.29, 0.24, 1)
BOOKED = (0.36, 0.16, 0.18, 1)
UNSUITABLE = (0.22, 0.22, 0.24, 1)


class TableSelectionScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.restaurant = None
        self.selected_table = None
        self.tables = []
        self._load_request = 0

        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(16),
        )

        self.heading = Label(
            text="CHOOSE YOUR TABLE",
            color=GOLD,
            font_size=dp(25),
            bold=True,
            size_hint_y=None,
            height=dp(60),
        )
        root.add_widget(self.heading)

        self.status = Label(
            text="Select your preferred seating.",
            color=CREAM,
            size_hint_y=None,
            height=dp(55),
        )
        root.add_widget(self.status)

        scroll = ScrollView(do_scroll_x=False)
        self.grid = GridLayout(
            cols=4,
            spacing=dp(9),
            size_hint_y=None,
        )
        self.grid.bind(
            minimum_height=self.grid.setter("height")
        )
        scroll.add_widget(self.grid)
        root.add_widget(scroll)

        actions = BoxLayout(
            size_hint_y=None,
            height=dp(55),
            spacing=dp(8),
        )

        back = Button(
            text="BACK",
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        back.bind(on_release=self.go_back)
        actions.add_widget(back)

        self.choose_button = Button(
            text="SELECT A TABLE",
            disabled=True,
            background_normal="",
            background_color=GOLD,
            color=DARK,
            bold=True,
        )
        self.choose_button.bind(
            on_release=self.continue_booking
        )
        actions.add_widget(self.choose_button)

        root.add_widget(actions)
        self.add_widget(root)

    def reset_session_state(self):
        self._load_request += 1
        self.restaurant = None
        self.selected_table = None
        self.tables = []
        self.guests = None
        self.booking_date = None
        self.booking_time = None
        self.grid.clear_widgets()
        self.choose_button.disabled = True
        self.heading.text = "CHOOSE YOUR TABLE"
        self.status.text = "Select your preferred seating."

    def show_restaurant(
        self, restaurant, guests, booking_date, booking_time
    ):
        self._load_request += 1
        request_id = self._load_request
        self.restaurant = restaurant
        self.guests = guests
        self.booking_date = booking_date
        self.booking_time = booking_time
        self.selected_table = None
        self.choose_button.disabled = True
        self.heading.text = restaurant["name"].upper()
        self.status.text = "Loading restaurant tables..."
        self.grid.clear_widgets()

        def worker():
            try:
                tables = cloud.get_available_tables(
                    restaurant["id"],
                    booking_date,
                    booking_time,
                    guests,
                )
                Clock.schedule_once(
                    lambda dt: self.display_tables(tables)
                    if request_id == self._load_request else None, 0
                )
            except Exception as exc:
                message = str(exc)
                Clock.schedule_once(
                    lambda dt: self.show_error(message)
                    if request_id == self._load_request else None, 0
                )

        start_request(worker, Clock)

    def show_error(self, message):
        self.status.text = "Unable to load tables: " + message

    def display_tables(self, tables):
        self.tables = tables or []
        self.grid.clear_widgets()
        self.status.text = (
            f"{len(self.tables)} tables | "
            f"{self.guests} guests | "
            "Capacity shown below"
        )

        for table in self.tables:
            capacity = int(table["capacity"])
            fits = (
                capacity >= self.guests
                and table.get("is_available") is True
            )

            button = Button(
                text=(
                    f'{table["table_number"]}\n'
                    f'{capacity} seats'
                ),
                size_hint_y=None,
                height=dp(100),
                background_normal="",
                background_color=(
                    AVAILABLE if fits
                    else BOOKED if table.get("is_available") is not True
                    else UNSUITABLE
                ),
                color=CREAM if fits else (0.75, 0.55, 0.55, 1),
                disabled=not fits,
                font_size=dp(12),
            )
            button.bind(
                on_release=lambda instance, t=table:
                    self.select_table(t)
            )
            self.grid.add_widget(button)

    def select_table(self, table):
        self.selected_table = table
        self.status.text = (
            f'{table["table_number"]} selected | '
            f'{table["capacity"]} seats'
        )
        self.choose_button.disabled = False

        for button in self.grid.children:
            if button.disabled:
                continue
            selected = button.text.startswith(
                table["table_number"] + "\n"
            )
            button.background_color = GOLD if selected else AVAILABLE
            button.color = DARK if selected else CREAM

    def continue_booking(self, instance):
        if not self.selected_table:
            return

        booking = self.manager.get_screen("booking")
        booking.selected_table = self.selected_table
        booking.selected_table_details = (
            self.booking_date,
            self.booking_time,
            self.guests,
            self.restaurant["id"],
        )
        booking.table_label.text = (
            "SELECTED TABLE: "
            + self.selected_table["table_number"]
        )
        self.manager.current = "booking"

    def go_back(self, instance):
        self.manager.current = "booking"
