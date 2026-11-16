
import sqlite3
from datetime import date, datetime
from pathlib import Path

from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput


# MER PLATES colours
DARK = (0.055, 0.055, 0.055, 1)
CARD = (0.12, 0.12, 0.12, 1)
GOLD = (0.79, 0.65, 0.42, 1)
CREAM = (0.96, 0.94, 0.90, 1)
MUTED = (0.68, 0.68, 0.68, 1)

DB_PATH = Path(App.get_running_app().user_data_dir) / "merplates.db" if App.get_running_app() else Path(__file__).resolve().parent / "merplates.db"

Window.clearcolor = DARK

RESTAURANTS = [
    "The Golden Table",
    "Sora London",
    "Maison Étoile",
    "The Ember Room",
    "Olive & Stone",
]

TIMES = [
    "12:00", "12:30", "13:00", "13:30",
    "14:00", "17:00", "17:30", "18:00",
    "18:30", "19:00", "19:30", "20:00",
    "20:30", "21:00",
]


# DATABASE

def connect_db():
    return sqlite3.connect(DB_PATH)


def initialise_database():
    with connect_db() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant TEXT NOT NULL,
                customer_name TEXT NOT NULL,
                booking_date TEXT NOT NULL,
                booking_time TEXT NOT NULL,
                guests INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_reservation(restaurant, name, booking_date, time, guests):
    with connect_db() as connection:
        connection.execute("""
            INSERT INTO reservations
                (restaurant, customer_name, booking_date,
                 booking_time, guests, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            restaurant,
            name,
            booking_date,
            time,
            guests,
            datetime.now().isoformat(timespec="seconds"),
        ))


def get_reservations():
    with connect_db() as connection:
        return connection.execute("""
            SELECT id, restaurant, customer_name,
                   booking_date, booking_time, guests
            FROM reservations
            ORDER BY booking_date, booking_time
        """).fetchall()


def delete_reservation(reservation_id):
    with connect_db() as connection:
        connection.execute(
            "DELETE FROM reservations WHERE id = ?",
            (reservation_id,)
        )


# INTERFACE HELPERS

def add_background(widget, colour, radius=16):
    with widget.canvas.before:
        Color(*colour)
        rectangle = RoundedRectangle(
            pos=widget.pos,
            size=widget.size,
            radius=[dp(radius)]
        )

    def update_rectangle(instance, value):
        rectangle.pos = instance.pos
        rectangle.size = instance.size

    widget.bind(pos=update_rectangle, size=update_rectangle)


def heading(text, size=18, colour=CREAM):
    return Label(
        text=text,
        font_size=f"{size}sp",
        bold=True,
        color=colour,
        size_hint_y=None,
        height=dp(44),
    )


def field_label(text):
    return Label(
        text=text,
        color=MUTED,
        font_size="13sp",
        halign="left",
        size_hint_y=None,
        height=dp(25),
    )


def gold_button(text, callback):
    button = Button(
        text=text,
        size_hint_y=None,
        height=dp(48),
        background_normal="",
        background_color=GOLD,
        color=DARK,
        bold=True,
    )
    button.bind(on_release=callback)
    return button


def show_message(title, message):
    content = BoxLayout(
        orientation="vertical",
        padding=dp(15),
        spacing=dp(10),
    )

    message_label = Label(
        text=message,
        color=CREAM,
        halign="center",
        valign="middle",
    )
    message_label.bind(
        size=lambda instance, value: setattr(
            instance, "text_size", (value[0], None)
        )
    )
    content.add_widget(message_label)

    popup = Popup(
        title=title,
        content=content,
        size_hint=(0.9, 0.4),
        separator_color=GOLD,
    )

    content.add_widget(
        gold_button("OK", lambda instance: popup.dismiss())
    )
    popup.open()


# BOOKING APP

class MerPlatesBooking(App):

    def build(self):
        self.title = "MER PLATES | Reservations"
        initialise_database()

        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(12),
        )

        self.show_booking_form()
        return self.root_layout

    def clear_screen(self):
        self.root_layout.clear_widgets()

    def show_booking_form(self, *args):
        self.clear_screen()

        self.root_layout.add_widget(
            heading("MER PLATES", 29, GOLD)
        )
        self.root_layout.add_widget(
            heading("RESERVE YOUR TABLE", 17)
        )

        scroll = ScrollView(do_scroll_x=False)

        form = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            padding=[dp(5), dp(8), dp(5), dp(20)],
            size_hint_y=None,
        )
        form.bind(minimum_height=form.setter("height"))

        form.add_widget(field_label("RESTAURANT"))
        self.restaurant_spinner = Spinner(
            text=RESTAURANTS[0],
            values=RESTAURANTS,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        form.add_widget(self.restaurant_spinner)

        form.add_widget(field_label("YOUR NAME"))
        self.name_input = TextInput(
            hint_text="Enter your name",
            multiline=False,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_active="",
            background_color=CARD,
            foreground_color=CREAM,
            hint_text_color=MUTED,
            padding=[dp(12), dp(12)],
        )
        form.add_widget(self.name_input)

        form.add_widget(field_label("DATE (YYYY-MM-DD)"))
        self.date_input = TextInput(
            text=date.today().isoformat(),
            multiline=False,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_active="",
            background_color=CARD,
            foreground_color=CREAM,
            padding=[dp(12), dp(12)],
        )
        form.add_widget(self.date_input)

        form.add_widget(field_label("TIME"))
        self.time_spinner = Spinner(
            text="19:00",
            values=TIMES,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        form.add_widget(self.time_spinner)

        form.add_widget(field_label("NUMBER OF GUESTS"))
        self.guests_spinner = Spinner(
            text="2",
            values=[str(number) for number in range(1, 11)],
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=CARD,
            color=CREAM,
        )
        form.add_widget(self.guests_spinner)

        form.add_widget(
            gold_button("CONFIRM RESERVATION", self.confirm_booking)
        )
        form.add_widget(
            gold_button("MY RESERVATIONS", self.show_reservations)
        )

        scroll.add_widget(form)
        self.root_layout.add_widget(scroll)

    def confirm_booking(self, instance):
        name = self.name_input.text.strip()
        date_text = self.date_input.text.strip()

        if not name:
            show_message("Missing information", "Please enter your name.")
            return

        try:
            selected_date = date.fromisoformat(date_text)
        except ValueError:
            show_message(
                "Invalid date",
                "Enter a date in YYYY-MM-DD format."
            )
            return

        if selected_date < date.today():
            show_message(
                "Invalid date",
                "Please choose today or a future date."
            )
            return

        selected_time = self.time_spinner.text

        if selected_time not in TIMES:
            show_message("Invalid time", "Please choose a valid time.")
            return

        if (
            selected_date == date.today()
            and selected_time <= datetime.now().strftime("%H:%M")
        ):
            show_message(
                "Invalid time",
                "Please choose a future reservation time."
            )
            return

        restaurant = self.restaurant_spinner.text
        guests = int(self.guests_spinner.text)

        save_reservation(
            restaurant,
            name,
            selected_date.isoformat(),
            selected_time,
            guests,
        )

        show_message(
            "Reservation saved",
            f"Your table request has been saved!\n\n"
            f"{restaurant}\n"
            f"{selected_date.isoformat()} at {selected_time}\n"
            f"{guests} guest(s)"
        )

    def show_reservations(self, *args):
        self.clear_screen()

        self.root_layout.add_widget(
            heading("MY RESERVATIONS", 24, GOLD)
        )

        scroll = ScrollView(do_scroll_x=False)

        reservations_layout = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None,
            padding=[0, dp(5), 0, dp(15)],
        )
        reservations_layout.bind(
            minimum_height=reservations_layout.setter("height")
        )

        reservations = get_reservations()

        if not reservations:
            reservations_layout.add_widget(
                heading("No reservations saved yet.", 15)
            )

        for reservation in reservations:
            (
                reservation_id,
                restaurant,
                name,
                booking_date,
                booking_time,
                guests,
            ) = reservation

            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(170),
                padding=dp(12),
                spacing=dp(5),
            )
            add_background(card, CARD)

            details = Label(
                text=(
                    f"[b]{restaurant}[/b]\n"
                    f"{booking_date} at {booking_time}\n"
                    f"{guests} guest(s) | {name}"
                ),
                markup=True,
                color=CREAM,
                halign="left",
                valign="middle",
            )
            details.bind(
                size=lambda widget, value: setattr(
                    widget, "text_size", (value[0], None)
                )
            )
            card.add_widget(details)

            cancel_button = gold_button(
                "CANCEL RESERVATION",
                lambda instance, rid=reservation_id:
                    self.cancel_booking(rid),
            )
            card.add_widget(cancel_button)

            reservations_layout.add_widget(card)

        scroll.add_widget(reservations_layout)
        self.root_layout.add_widget(scroll)

        self.root_layout.add_widget(
            gold_button("BACK TO BOOKING", self.show_booking_form)
        )

    def cancel_booking(self, reservation_id):
        delete_reservation(reservation_id)
        self.show_reservations()


if __name__ == "__main__":
    MerPlatesBooking().run()
