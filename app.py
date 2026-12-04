
from pathlib import Path
from datetime import date, datetime
from session_guard import session_guard, start_request

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.popup import Popup

from booking import initialise_database, show_message
from cloud import cloud, CloudError

from home_v2 import HomeV2Screen
from explore_screen import ExploreScreen
from restaurant_details import RestaurantDetailsScreen
from booking_ui_v2 import (
    build_booking_ui,
    update_booking_restaurant,
)
from reservations_ui_v2 import build_reservations_ui
from profile_screen import ProfileScreen
from table_selection import TableSelectionScreen
from restaurant_menu import RestaurantMenuScreen
from auth_screens import AuthScreen, RegisterScreen

from mer_design import BLACK, GOLD, WHITE, MUTED, button


BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "assets" / "images"

Window.clearcolor = BLACK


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
    "12:00",
    "12:30",
    "13:00",
    "13:30",
    "14:00",
    "17:00",
    "17:30",
    "18:00",
    "18:30",
    "19:00",
    "19:30",
    "20:00",
    "20:30",
    "21:00",
]


# ==========================================
# WELCOME SCREEN
# ==========================================

class WelcomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(
            orientation="vertical",
            padding=[
                dp(25),
                dp(45),
                dp(25),
                dp(45),
            ],
            spacing=dp(15),
        )

        root.add_widget(Label())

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
                color=WHITE,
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

        root.add_widget(Label())

        root.add_widget(
            button(
                "EXPLORE RESTAURANTS",
                self.open_discover,
                primary=True,
                height=58,
            )
        )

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
# BOOKING LOGIC
# ==========================================

class BookingScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.selected_restaurant = RESTAURANTS[0]
        self.selected_table = None
        self.selected_table_details = None
        self.booking_in_progress = False

        build_booking_ui(self, RESTAURANTS, TIMES)

    def reset_session_state(self):
        self.name_input.text = ""
        self.phone_input.text = ""
        self.date_input.text = date.today().isoformat()
        self.time_spinner.text = "19:00"
        self.guests_spinner.text = "2"
        self.select_restaurant(RESTAURANTS[0])
        self.selected_table = None
        self.selected_table_details = None
        self.table_label.text = "NO TABLE SELECTED"

    def select_restaurant(self, restaurant):
        update_booking_restaurant(self, restaurant)

    def validate_booking_details(self):
        name = self.name_input.text.strip()

        if not name:
            show_message(
                "Missing information",
                "Please enter your name.",
            )
            return None

        phone = self.phone_input.text.strip()
        phone_digits = "".join(c for c in phone if c.isdigit())

        if not phone:
            show_message(
                "Missing information",
                "Please enter your phone number.",
            )
            return None

        if (
            len(phone_digits) < 7
            or len(phone_digits) > 15
            or not all(c.isdigit() or c in "+ " for c in phone)
            or phone.count("+") > 1
            or ("+" in phone and not phone.startswith("+"))
        ):
            show_message(
                "Invalid phone number",
                "Please enter a valid phone number.",
            )
            return None

        date_text = self.date_input.text.strip()
        selected_time = self.time_spinner.text

        try:
            selected_date = date.fromisoformat(date_text)
        except ValueError:
            show_message(
                "Invalid date",
                "Use YYYY-MM-DD format.",
            )
            return None

        if selected_date < date.today():
            show_message(
                "Invalid date",
                "Please choose today or a future date.",
            )
            return None

        if selected_time not in TIMES:
            show_message(
                "Invalid time",
                "Please select a valid time.",
            )
            return None

        if (
            selected_date == date.today()
            and selected_time <= datetime.now().strftime("%H:%M")
        ):
            show_message(
                "Invalid time",
                "Please choose a future time.",
            )
            return None

        try:
            guests = int(self.guests_spinner.text)
        except ValueError:
            show_message(
                "Invalid guests",
                "Please choose a valid guest count.",
            )
            return None

        if not 1 <= guests <= 10:
            show_message(
                "Invalid guests",
                "Please choose between 1 and 10 guests.",
            )
            return None

        restaurant = self.selected_restaurant
        restaurant_id = restaurant.get("id")

        if restaurant_id is None:
            show_message(
                "Restaurant unavailable",
                "Please log in again to load restaurants.",
            )
            return None

        return (
            name,
            selected_date.isoformat(),
            selected_time,
            guests,
            restaurant,
            restaurant_id,
        )

    def open_table_selection(self, instance):
        if self.booking_in_progress:
            return

        details = self.validate_booking_details()

        if details is None:
            return

        (
            name,
            booking_date,
            booking_time,
            guests,
            restaurant,
            restaurant_id,
        ) = details

        self.selected_table = None
        self.selected_table_details = None
        self.table_label.text = "NO TABLE SELECTED"

        manager = App.get_running_app().manager

        table_screen = manager.get_screen(
            "table_selection"
        )

        table_screen.show_restaurant(
            restaurant,
            guests,
            booking_date,
            booking_time,
        )

        manager.current = "table_selection"

    def confirm(self, instance):
        if self.booking_in_progress:
            return

        details = self.validate_booking_details()

        if details is None:
            return

        (
            name,
            booking_date,
            booking_time,
            guests,
            restaurant,
            restaurant_id,
        ) = details

        if not self.selected_table:
            show_message(
                "Choose a table",
                "Please select an available table first.",
            )
            return

        expected_details = (
            booking_date,
            booking_time,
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

        table = dict(self.selected_table)

        try:
            capacity = int(table["capacity"])
            table_id = table["id"]
            table_number = str(table["table_number"])
        except (KeyError, TypeError, ValueError):
            show_message(
                "Invalid table",
                "Please select your table again.",
            )
            return

        if capacity < guests:
            show_message(
                "Table too small",
                "Please choose a larger table.",
            )
            return

        restaurant_name = restaurant["name"]
        booking_phone = self.phone_input.text.strip()

        self.booking_in_progress = True

        instance.disabled = True
        instance.text = "CONFIRMING..."

        def worker():
            try:
                cloud.book_restaurant_table(
                    restaurant_id,
                    table_id,
                    booking_date,
                    booking_time,
                    guests,
                    booking_phone,
                )

            except Exception as error:
                error_message = str(error)

                def failed(dt):
                    self.booking_in_progress = False
                    instance.disabled = False
                    instance.text = "CONFIRM RESERVATION"

                    show_message(
                        "Booking failed",
                        error_message,
                    )

                Clock.schedule_once(failed, 0)
                return

            def succeeded(dt):
                self.booking_in_progress = False

                instance.disabled = False
                instance.text = "CONFIRM RESERVATION"

                show_message(
                    "Reservation saved",
                    "Your reservation was saved!\n\n"
                    f"{restaurant_name}\n"
                    f"{booking_date} at {booking_time}\n"
                    f"{guests} guest(s)\n"
                    f"Table {table_number}",
                )

                self.name_input.text = ""

                self.selected_table = None
                self.selected_table_details = None

                self.table_label.text = "NO TABLE SELECTED"

            Clock.schedule_once(succeeded, 0)

        start_request(worker, Clock)

    def go_back(self, instance):
        if self.booking_in_progress:
            show_message(
                "Please wait",
                "Your reservation is being confirmed.",
            )
            return

        App.get_running_app().manager.current = "discover"


# ==========================================
# MY BOOKINGS
# ==========================================

class ReservationsScreenV2(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._load_request = 0
        self._cancellations_in_progress = set()

    def on_pre_enter(self, *args):
        super().on_pre_enter(*args)
        self.load_reservations()

    def reset_session_state(self):
        self._load_request += 1
        self._cancellations_in_progress.clear()
        self.clear_widgets()

    def load_reservations(self):
        self._load_request += 1
        request_id = self._load_request

        # Display feedback immediately while Supabase responds.
        self.clear_widgets()
        self.add_widget(
            Label(
                text="LOADING RESERVATIONS...",
                color=GOLD,
                font_size="16sp",
            )
        )

        def worker():
            try:
                records = cloud.get_reservations()
            except Exception as error:
                error_message = str(error)

                def failed(dt):
                    if request_id != self._load_request:
                        return
                    self.clear_widgets()
                    self.add_widget(
                        Label(
                            text="COULD NOT LOAD RESERVATIONS\nPlease try again.",
                            color=WHITE,
                            halign="center",
                        )
                    )
                    show_message(
                        "Could not load reservations",
                        error_message,
                    )

                Clock.schedule_once(failed, 0)
                return

            def succeeded(dt):
                if request_id != self._load_request:
                    return
                build_reservations_ui(self, records, RESTAURANTS)

            Clock.schedule_once(succeeded, 0)

        start_request(worker, Clock)

    def cancel(self, reservation_id):
        if reservation_id is None:
            return

        if reservation_id in self._cancellations_in_progress:
            return

        self._cancellations_in_progress.add(reservation_id)

        def worker():
            try:
                cloud.cancel_reservation(reservation_id)
            except Exception as error:
                error_message = str(error)

                def failed(dt):
                    self._cancellations_in_progress.discard(reservation_id)
                    show_message("Cancellation failed", error_message)

                Clock.schedule_once(failed, 0)
                return

            def succeeded(dt):
                self._cancellations_in_progress.discard(reservation_id)
                self.load_reservations()

            Clock.schedule_once(succeeded, 0)

        start_request(worker, Clock)


# ==========================================
# MAIN APPLICATION
# ==========================================

class MerPlatesApp(App):

    def clear_session_state(self):
        for name in ("booking", "table_selection", "reservations"):
            self.manager.get_screen(name).reset_session_state()

        profile = self.manager.get_screen("profile")
        profile.name_label.text = "MER PLATES MEMBER"
        profile.email_label.text = "No email available"

        login = self.manager.get_screen("login")
        login.email.text = ""
        login.password.text = ""

        register = self.manager.get_screen("register")
        register.full_name_input.text = ""
        register.email.text = ""
        register.password.text = ""

    def on_start(self):
        Window.bind(
            on_keyboard=self.handle_android_back
        )

        self._last_back_time = 0

    def handle_android_back(self, window, key, *args):
        if key not in (27, 1001):
            return False

        manager = self.manager
        current = manager.current

        if current in ("login", "register") and session_guard.busy:
            show_message(
                "Please wait",
                "Authentication is still in progress."
            )
            return True

        if current == "booking":
            booking = manager.get_screen("booking")

            if booking.booking_in_progress:
                show_message(
                    "Please wait",
                    "Your reservation is being confirmed.",
                )
                return True

        destinations = {
            "restaurant_details": "discover",
            "booking": "restaurant_details",
            "table_selection": "booking",
            "restaurant_menu": "restaurant_details",
            "explore": "discover",
            "reservations": "discover",
            "profile": "discover",
            "register": "login",
            "login": "welcome",
        }

        if current in destinations:
            destination = destinations[current]

            if (
                destination == "restaurant_details"
                and manager.has_screen(
                    "restaurant_details"
                )
            ):
                details_screen = manager.get_screen(
                    "restaurant_details"
                )

                if details_screen.restaurant is None:
                    destination = "discover"

            if manager.has_screen(destination):
                manager.current = destination
                return True

        if current in ("discover", "welcome"):
            import time

            now = time.monotonic()

            if now - self._last_back_time < 2:
                self.stop()
                return True

            self._last_back_time = now

            notice = Popup(
                title="MER PLATES",
                content=Label(
                    text="Press Back again to exit"
                ),
                size_hint=(0.75, 0.25),
                auto_dismiss=True,
            )

            notice.open()

            Clock.schedule_once(
                lambda dt: notice.dismiss(),
                1.5,
            )

            return True

        return False

    def build(self):
        self.title = "MER PLATES"

        initialise_database()

        self.manager = ScreenManager()

        self.manager.add_widget(
            AuthScreen(name="login")
        )

        self.manager.add_widget(
            RegisterScreen(name="register")
        )

        self.manager.add_widget(
            WelcomeScreen(name="welcome")
        )

        self.manager.add_widget(
            HomeV2Screen(
                RESTAURANTS,
                name="discover",
            )
        )

        self.manager.add_widget(
            ExploreScreen(
                RESTAURANTS,
                name="explore",
            )
        )

        self.manager.add_widget(
            RestaurantDetailsScreen(
                name="restaurant_details"
            )
        )

        self.manager.add_widget(
            BookingScreen(name="booking")
        )

        self.manager.add_widget(
            ReservationsScreenV2(
                name="reservations"
            )
        )

        self.manager.add_widget(
            RestaurantMenuScreen(
                name="restaurant_menu"
            )
        )

        self.manager.add_widget(
            TableSelectionScreen(
                name="table_selection"
            )
        )

        self.manager.add_widget(
            ProfileScreen(name="profile")
        )

        self.manager.current = "welcome"

        return self.manager


if __name__ == "__main__":
    MerPlatesApp().run()
