from kivy.animation import Animation
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.properties import NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

from mer_design import GOLD, MUTED, SURFACE

TABS = ("HOME", "EXPLORE", "BOOKINGS", "PROFILE")


class GoldNavigation(BoxLayout):
    light_position = NumericProperty(0)

    def __init__(self, selected=0, **kwargs):
        super().__init__(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(68),
            padding=[dp(8), dp(6), dp(8), dp(9)],
            spacing=0,
            **kwargs
        )

        self.selected = selected
        self.buttons = []

        with self.canvas.before:
            Color(*SURFACE)
            self.background = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[dp(12)],
            )

        with self.canvas.after:
            Color(*GOLD)
            self.light = RoundedRectangle(
                pos=self.pos,
                size=(dp(42), dp(3)),
                radius=[dp(2)],
            )

        self.bind(
            pos=self.update_graphics,
            size=self.update_graphics,
            light_position=self.update_graphics,
        )

        for index, title in enumerate(TABS):
            item = Button(
                text=title,
                background_normal="",
                background_down="",
                background_color=(0, 0, 0, 0),
                color=GOLD if index == selected else MUTED,
                font_size="11sp",
                bold=True,
            )
            item.bind(
                on_release=lambda instance, i=index:
                    self.select_tab(i)
            )
            self.buttons.append(item)
            self.add_widget(item)

        Clock.schedule_once(self.animate_into_place, 0)

    def update_graphics(self, *args):
        self.background.pos = self.pos
        self.background.size = self.size

        usable_width = max(
            0, self.width - dp(16)
        )
        tab_width = usable_width / 4

        center_x = (
            self.x
            + dp(8)
            + tab_width * (self.light_position + 0.5)
        )

        self.light.pos = (
            center_x - dp(21),
            self.y + dp(4),
        )
        self.light.size = (dp(42), dp(3))

    def animate_into_place(self, *args):
        app = App.get_running_app()

        previous = getattr(
            app, "_mer_previous_tab", self.selected
        )

        self.light_position = previous

        Animation.cancel_all(self, "light_position")

        Animation(
            light_position=self.selected,
            duration=0.35,
            t="out_cubic",
        ).start(self)

        self.update_colors()

    def update_colors(self):
        for index, item in enumerate(self.buttons):
            item.color = (
                GOLD if index == self.selected else MUTED
            )



    def select_tab(self, index):
        if index not in range(4):
            return

        app = App.get_running_app()
        manager = app.manager

        destinations = (
            "discover",
            "explore",
            "reservations",
            "profile"
        )

        destination = destinations[index]

        if not manager.has_screen(destination):
            return

        previous = getattr(
            app, "_mer_selected_tab", self.selected
        )

        app._mer_previous_tab = previous
        app._mer_selected_tab = index

        self.selected = index
        self.update_colors()

        Animation.cancel_all(
            self, "light_position"
        )

        Animation(
            light_position=index,
            duration=0.35,
            t="out_cubic"
        ).start(self)

        if manager.current != destination:
            manager.current = destination
