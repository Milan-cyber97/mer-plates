
from session_guard import session_guard, start_request

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

from cloud import cloud, CloudError
from mer_design import (
    BLACK, SURFACE, GOLD, WHITE, MUTED,
    rounded, text, button
)
from gold_navigation import GoldNavigation


class ProfileScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(orientation="vertical")
        rounded(root, BLACK, 0)

        scroll = ScrollView(
            do_scroll_x=False,
            bar_width=0
        )

        body = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[dp(20), dp(15), dp(20), dp(28)],
            spacing=dp(12),
        )
        body.bind(
            minimum_height=body.setter("height")
        )

        body.add_widget(
            text("MER PLATES", 26, GOLD, 45, True)
        )

        body.add_widget(
            text("MY PROFILE", 25, WHITE, 47, True)
        )

        avatar = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(102),
            padding=dp(9),
        )
        rounded(avatar, SURFACE, 20)

        avatar.add_widget(
            text(
                "✦", 47, GOLD, 80, True,
                align="center"
            )
        )
        body.add_widget(avatar)

        self.name_label = text(
            "Loading...",
            22, WHITE, 41, True,
            align="center"
        )

        self.email_label = text(
            "",
            13, MUTED, 32,
            align="center"
        )

        body.add_widget(self.name_label)
        body.add_widget(self.email_label)

        body.add_widget(
            text("ACCOUNT", 17, GOLD, 44, True)
        )

        body.add_widget(
            button(
                "MY RESERVATIONS    ›",
                self.open_bookings,
                height=55
            )
        )

        body.add_widget(
            button(
                "EDIT PERSONAL INFORMATION    ›",
                self.show_personal,
                height=54
            )
        )

        body.add_widget(
            button(
                "CHANGE PASSWORD    ›",
                self.show_settings,
                height=54
            )
        )

        body.add_widget(
            button(
                "HELP & SUPPORT    ›",
                self.show_help,
                height=54
            )
        )

        body.add_widget(
            button(
                "ABOUT MER PLATES    ›",
                self.show_about,
                height=54
            )
        )

        body.add_widget(
            button(
                "LOG OUT",
                self.logout,
                primary=True,
                height=55
            )
        )

        scroll.add_widget(body)
        root.add_widget(scroll)

        self.gold_nav = GoldNavigation(selected=3)
        root.add_widget(self.gold_nav)

        self.add_widget(root)

    def on_pre_enter(self, *args):
        user = cloud.user or {}
        metadata = user.get("user_metadata") or {}

        self.name_label.text = (
            metadata.get("full_name")
            or "MER PLATES MEMBER"
        )

        self.email_label.text = (
            user.get("email")
            or "No email available"
        )

        self.gold_nav.selected = 3
        self.gold_nav.animate_into_place()

    def open_bookings(self, instance):
        App.get_running_app().manager.current = (
            "reservations"
        )

    def _show_info(self, heading, message):
        content = Label(
            text=message,
            color=WHITE,
            halign="center",
            valign="middle"
        )

        content.bind(
            size=lambda widget, size:
                setattr(widget, "text_size", size)
        )

        Popup(
            title=heading,
            content=content,
            size_hint=(0.88, None),
            height=dp(250),
            separator_color=GOLD,
        ).open()

    def _field(self, value="", password=False):
        return TextInput(
            text=value,
            multiline=False,
            password=password,
            size_hint_y=None,
            height=dp(52),
            background_normal="",
            background_active="",
            background_color=SURFACE,
            foreground_color=WHITE,
            cursor_color=GOLD,
            padding=[dp(12), dp(13)],
        )

    def _run_request(
        self, action, on_success, on_error=None
    ):
        # Keep the interface responsive during requests.
        def worker():
            try:
                action()
            except Exception as error:
                message = str(error)

                def failed(dt):
                    if on_error:
                        on_error()

                    self._show_info(
                        "UPDATE FAILED",
                        message
                    )

                Clock.schedule_once(failed, 0)

            else:
                Clock.schedule_once(
                    lambda dt: on_success(), 0
                )

        start_request(worker, Clock)

    def _form_popup(self, heading, panel, height):
        """
        Create a scrollable popup with enough space
        between Kivy's title and the form fields.
        """

        panel.size_hint_y = None
        panel.bind(
            minimum_height=panel.setter("height")
        )

        scroll = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            bar_width=dp(3)
        )

        scroll.add_widget(panel)

        popup = Popup(
            title=heading,
            content=scroll,
            size_hint=(0.92, None),
            height=min(dp(height), Window.height * 0.85),
            separator_color=GOLD,
            auto_dismiss=False,
        )

        return popup

    def show_personal(self, instance):
        panel = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[
                dp(15), dp(24),
                dp(15), dp(18)
            ],
            spacing=dp(14)
        )

        panel.bind(
            minimum_height=panel.setter("height")
        )

        panel.add_widget(
            text("FULL NAME", 13, GOLD, 28, True)
        )

        metadata = (
            (cloud.user or {}).get("user_metadata")
            or {}
        )

        name_input = self._field(
            metadata.get("full_name", "")
        )
        panel.add_widget(name_input)

        panel.add_widget(
            text(
                "Your email address is not changed here.",
                12, MUTED, 38
            )
        )

        popup = self._form_popup(
            "EDIT PERSONAL INFORMATION",
            panel,
            360
        )

        def save(instance):
            name = name_input.text.strip()

            if not name:
                self._show_info(
                    "MISSING NAME",
                    "Please enter your full name."
                )
                return

            save_button.disabled = True
            save_button.text = "SAVING..."

            def success():
                popup.dismiss()
                self.on_pre_enter()
                self._show_info(
                    "PROFILE UPDATED",
                    "Your full name has been saved."
                )

            def request():
                cloud.update_full_name(name)

            def failed():
                save_button.disabled = False
                save_button.text = "SAVE CHANGES"

            self._run_request(
                request,
                success,
                failed
            )

        save_button = button(
            "SAVE CHANGES",
            save,
            primary=True,
            height=50
        )
        panel.add_widget(save_button)

        panel.add_widget(
            button(
                "CANCEL",
                lambda _: popup.dismiss(),
                height=45
            )
        )

        popup.open()

    def show_settings(self, instance):
        panel = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            padding=[
                dp(15), dp(24),
                dp(15), dp(18)
            ],
            spacing=dp(12)
        )

        panel.bind(
            minimum_height=panel.setter("height")
        )

        panel.add_widget(
            text("NEW PASSWORD", 13, GOLD, 27, True)
        )

        password_input = self._field(password=True)
        panel.add_widget(password_input)

        panel.add_widget(
            text(
                "CONFIRM NEW PASSWORD",
                13, GOLD, 27, True
            )
        )

        confirm_input = self._field(password=True)
        panel.add_widget(confirm_input)

        popup = self._form_popup(
            "CHANGE PASSWORD",
            panel,
            430
        )

        def save(instance):
            password = password_input.text

            if len(password) < 8:
                self._show_info(
                    "PASSWORD TOO SHORT",
                    "Use at least 8 characters."
                )
                return

            if password != confirm_input.text:
                self._show_info(
                    "PASSWORDS DO NOT MATCH",
                    "Please enter matching passwords."
                )
                return

            save_button.disabled = True
            save_button.text = "UPDATING..."

            def success():
                popup.dismiss()

                password_input.text = ""
                confirm_input.text = ""

                self._show_info(
                    "PASSWORD UPDATED",
                    "Your password was changed."
                )

            def failed():
                save_button.disabled = False
                save_button.text = "UPDATE PASSWORD"

            self._run_request(
                lambda: cloud.change_password(password),
                success,
                failed
            )

        save_button = button(
            "UPDATE PASSWORD",
            save,
            primary=True,
            height=50
        )
        panel.add_widget(save_button)

        panel.add_widget(
            button(
                "CANCEL",
                lambda _: popup.dismiss(),
                height=45
            )
        )

        popup.open()

    def show_help(self, instance):
        self._show_info(
            "HELP & SUPPORT",
            "Open My Reservations to review "
            "or cancel bookings."
        )

    def show_about(self, instance):
        self._show_info(
            "ABOUT MER PLATES",
            "MER PLATES\n"
            "Luxury restaurant discovery "
            "and reservations\n"
            "University project"
        )

    def logout(self, instance):
        panel = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        panel.add_widget(
            text(
                "Are you sure you want to log out?",
                15, WHITE, 55
            )
        )

        popup = Popup(
            title="LOG OUT",
            content=panel,
            size_hint=(0.88, None),
            height=dp(240),
            separator_color=GOLD,
        )

        def confirm(instance):
            popup.dismiss()

            if session_guard.busy:
                self._show_info(
                    "PLEASE WAIT",
                    "An operation is still running. "
                    "Please try logging out again shortly."
                )
                return

            app = App.get_running_app()
            cloud.logout()
            app.clear_session_state()
            app.manager.current = "login"

        panel.add_widget(
            button(
                "YES, LOG OUT",
                confirm,
                primary=True,
                height=48
            )
        )

        panel.add_widget(
            button(
                "CANCEL",
                lambda _: popup.dismiss(),
                height=48
            )
        )

        popup.open()
