
from datetime import date, datetime

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.label import Label

from mer_design import (
    BLACK, SURFACE, GOLD, WHITE, MUTED,
    rounded, text, button, photo
)
from gold_navigation import GoldNavigation


def build_reservations_ui(screen, records, restaurants):
    screen.clear_widgets()

    root = BoxLayout(
        orientation="vertical",
        spacing=0
    )
    rounded(root, BLACK, 0)

    # ======================================
    # HEADER
    # ======================================

    header = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        height=dp(137),
        padding=[
            dp(18), dp(12),
            dp(18), dp(10)
        ],
        spacing=dp(5)
    )

    header.add_widget(
        text("MER PLATES", 25, GOLD, 43, True)
    )

    header.add_widget(
        text("MY BOOKINGS", 26, WHITE, 43, True)
    )

    header.add_widget(
        text(
            "Manage your restaurant reservations",
            13,
            MUTED,
            25
        )
    )

    root.add_widget(header)

    # ======================================
    # UPCOMING / PAST TABS
    # ======================================

    tabs = BoxLayout(
        orientation="horizontal",
        size_hint_y=None,
        height=dp(66),
        padding=[
            dp(16), dp(8),
            dp(16), dp(8)
        ],
        spacing=dp(10)
    )

    root.add_widget(tabs)

    # ======================================
    # SCROLLABLE CONTENT
    # ======================================

    scroll = ScrollView(
        do_scroll_x=False,
        bar_width=0
    )

    content = BoxLayout(
        orientation="vertical",
        size_hint_y=None,
        padding=[
            dp(16), dp(14),
            dp(16), dp(28)
        ],
        spacing=dp(18)
    )

    content.bind(
        minimum_height=content.setter("height")
    )

    scroll.add_widget(content)
    root.add_widget(scroll)

    # ======================================
    # CLASSIFY RESERVATIONS
    # ======================================

    now = datetime.now()

    upcoming = []
    past = []

    for record in records or []:
        booking_date = str(
            record.get("booking_date") or ""
        )[:10]

        booking_time = str(
            record.get("booking_time") or ""
        )[:5]

        status = str(
            record.get("status") or ""
        ).strip().lower()

        is_cancelled = status in (
            "cancelled",
            "canceled"
        )

        try:
            booking_datetime = datetime.strptime(
                booking_date + " " + booking_time,
                "%Y-%m-%d %H:%M"
            )

            is_future = booking_datetime >= now

        except ValueError:
            is_future = booking_date >= date.today().isoformat()

        if is_future and not is_cancelled:
            upcoming.append(record)
        else:
            past.append(record)

    upcoming.sort(
        key=lambda r: (
            str(r.get("booking_date") or ""),
            str(r.get("booking_time") or "")
        )
    )

    past.sort(
        key=lambda r: (
            str(r.get("booking_date") or ""),
            str(r.get("booking_time") or "")
        ),
        reverse=True
    )

    # ======================================
    # MATCH RESTAURANT DETAILS
    # ======================================

    by_id = {
        str(r.get("id")): r
        for r in restaurants
        if r.get("id") is not None
    }

    by_name = {
        str(r.get("name", "")).strip().lower(): r
        for r in restaurants
        if r.get("name")
    }

    def restaurant_for(record):
        restaurant = by_id.get(
            str(record.get("restaurant_id"))
        )

        if restaurant:
            return restaurant

        name = str(
            record.get("restaurant_name") or ""
        ).strip().lower()

        return by_name.get(name, {})

    def format_date(value):
        raw = str(value or "")[:10]

        try:
            return datetime.strptime(
                raw,
                "%Y-%m-%d"
            ).strftime("%d %b %Y")
        except ValueError:
            return raw or "Date unavailable"

    def format_time(value):
        raw = str(value or "")[:5]

        try:
            return datetime.strptime(
                raw,
                "%H:%M"
            ).strftime("%I:%M %p")
        except ValueError:
            return raw or "Time unavailable"

    # ======================================
    # NAVIGATION
    # ======================================

    def open_explore(instance):
        App.get_running_app().manager.current = (
            "explore"
        )

    # ======================================
    # CANCEL CONFIRMATION
    # ======================================

    def confirm_cancel(reservation_id):
        if reservation_id is None:
            return

        popup_body = BoxLayout(
            orientation="vertical",
            padding=dp(14),
            spacing=dp(12)
        )

        message = Label(
            text=(
                "Are you sure you want to\n"
                "cancel this reservation?"
            ),
            color=WHITE,
            font_size="15sp",
            halign="center",
            valign="middle"
        )

        message.bind(
            size=lambda obj, size: setattr(
                obj,
                "text_size",
                size
            )
        )

        popup_body.add_widget(message)

        actions = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(50),
            spacing=dp(8)
        )

        popup = Popup(
            title="CANCEL BOOKING",
            content=popup_body,
            size_hint=(0.9, None),
            height=dp(230),
            separator_color=GOLD
        )

        actions.add_widget(
            button(
                "KEEP",
                lambda instance: popup.dismiss(),
                height=48
            )
        )

        def cancel_booking(instance):
            popup.dismiss()
            screen.cancel(reservation_id)

        actions.add_widget(
            button(
                "YES, CANCEL",
                cancel_booking,
                primary=True,
                height=48
            )
        )

        popup_body.add_widget(actions)
        popup.open()

    # ======================================
    # RESERVATION CARD
    # ======================================

    def add_card(record, is_upcoming):
        restaurant = restaurant_for(record)

        restaurant_name = (
            restaurant.get("name")
            or record.get("restaurant_name")
            or (
                "Restaurant #"
                + str(record.get("restaurant_id"))
                if record.get("restaurant_id") is not None
                else "Restaurant reservation"
            )
        )

        cuisine = str(
            restaurant.get("cuisine") or ""
        )

        location = str(
            restaurant.get("location") or ""
        )

        booking_date = format_date(
            record.get("booking_date")
        )

        booking_time = format_time(
            record.get("booking_time")
        )

        guests = record.get(
            "guests",
            record.get("party_size", "—")
        )

        status = str(
            record.get("status") or ""
        ).strip().lower()

        is_cancelled = status in (
            "cancelled",
            "canceled"
        )

        # IMPORTANT:
        # Height is calculated automatically
        # from the actual child widgets.

        card = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=dp(12),
            spacing=dp(9)
        )

        card.bind(
            minimum_height=card.setter("height")
        )

        rounded(card, SURFACE, 18)

        # RESTAURANT IMAGE

        card.add_widget(
            photo(
                restaurant.get(
                    "image",
                    "fine_dining.png"
                ),
                150
            )
        )

        # RESTAURANT NAME

        card.add_widget(
            text(
                restaurant_name,
                20,
                WHITE,
                40,
                True
            )
        )

        # CUISINE AND LOCATION

        description = "  |  ".join(
            value
            for value in (cuisine, location)
            if value
        )

        if description:
            card.add_widget(
                text(
                    description,
                    12,
                    MUTED,
                    29
                )
            )

        # DATE

        card.add_widget(
            text(
                "DATE  " + booking_date,
                13,
                GOLD,
                30,
                True
            )
        )

        # TIME

        card.add_widget(
            text(
                "TIME  " + booking_time,
                13,
                GOLD,
                30,
                True
            )
        )

        # GUESTS

        card.add_widget(
            text(
                f"GUESTS  {guests}",
                13,
                WHITE,
                30
            )
        )

        # STATUS

        if is_cancelled:
            status_label = "CANCELLED"
        elif is_upcoming:
            status_label = "UPCOMING"
        else:
            status_label = "COMPLETED"

        card.add_widget(
            text(
                status_label,
                12,
                MUTED if is_cancelled else GOLD,
                28,
                True
            )
        )

        # CANCEL BUTTON

        if is_upcoming:
            card.add_widget(
                button(
                    "CANCEL BOOKING",
                    lambda instance, rid=record.get("id"):
                        confirm_cancel(rid),
                    height=48
                )
            )

        content.add_widget(card)

    # ======================================
    # TAB SWITCHING
    # ======================================

    tab_buttons = {}

    def show_group(group):
        content.clear_widgets()

        for key, widget in tab_buttons.items():
            active = key == group

            widget.design_fill.rgba = (
                GOLD if active else SURFACE
            )

            widget.color = (
                BLACK if active else WHITE
            )

        selected = (
            upcoming
            if group == "upcoming"
            else past
        )

        if not selected:
            if group == "upcoming":
                message = (
                    "NO UPCOMING BOOKINGS\n\n"
                    "Your next extraordinary dining "
                    "experience is waiting."
                )
            else:
                message = (
                    "NO PAST BOOKINGS\n\n"
                    "Your dining history will appear here."
                )

            empty = Label(
                text=message,
                color=MUTED,
                font_size="14sp",
                halign="center",
                valign="middle",
                size_hint_y=None,
                height=dp(150)
            )

            empty.bind(
                size=lambda widget, size: setattr(
                    widget,
                    "text_size",
                    size
                )
            )

            content.add_widget(empty)

            if group == "upcoming":
                content.add_widget(
                    button(
                        "EXPLORE RESTAURANTS",
                        open_explore,
                        primary=True,
                        height=52
                    )
                )

        else:
            for record in selected:
                add_card(
                    record,
                    group == "upcoming"
                )

        scroll.scroll_y = 1

    # ======================================
    # CREATE TAB BUTTONS
    # ======================================

    for title, group, count in [
        ("UPCOMING", "upcoming", len(upcoming)),
        ("PAST", "past", len(past))
    ]:
        tab = button(
            f"{title} ({count})",
            lambda instance, g=group: show_group(g),
            primary=(group == "upcoming"),
            height=48
        )

        tab_buttons[group] = tab
        tabs.add_widget(tab)

    # ======================================
    # FIXED BOTTOM NAVIGATION
    # ======================================

    root.add_widget(
        GoldNavigation(selected=2)
    )

    screen.add_widget(root)

    # Show upcoming bookings first.
    show_group("upcoming")
