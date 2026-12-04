import ast
import unittest
from pathlib import Path
from datetime import date
from types import SimpleNamespace
from unittest.mock import Mock


def load_method(filename, class_name, method_name, namespace):
    tree = ast.parse(Path(filename).read_text())

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == class_name
    )

    method = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == method_name
    )

    module = ast.Module(body=[method], type_ignores=[])
    exec(compile(module, filename, "exec"), namespace)
    return namespace[method_name]


class TestSessionReset(unittest.TestCase):

    def test_booking_details_reset(self):
        restaurant = {"name": "Test restaurant"}

        reset = load_method(
            "app.py",
            "BookingScreen",
            "reset_session_state",
            {"date": date, "RESTAURANTS": [restaurant]}
        )

        screen = SimpleNamespace(
            name_input=SimpleNamespace(text="Test customer"),
            phone_input=SimpleNamespace(text="07000000000"),
            date_input=SimpleNamespace(text="2099-12-31"),
            time_spinner=SimpleNamespace(text="21:00"),
            guests_spinner=SimpleNamespace(text="8"),
            selected_table={"id": 1},
            selected_table_details=("old booking",),
            table_label=SimpleNamespace(text="TABLE 1"),
            select_restaurant=Mock()
        )

        reset(screen)

        self.assertEqual(screen.name_input.text, "")
        self.assertEqual(screen.phone_input.text, "")
        self.assertEqual(
            screen.date_input.text, date.today().isoformat()
        )
        self.assertEqual(screen.time_spinner.text, "19:00")
        self.assertEqual(screen.guests_spinner.text, "2")
        self.assertIsNone(screen.selected_table)
        self.assertIsNone(screen.selected_table_details)
        self.assertEqual(
            screen.table_label.text, "NO TABLE SELECTED"
        )
        screen.select_restaurant.assert_called_once_with(
            restaurant
        )

    def test_reservation_cache_reset(self):
        reset = load_method(
            "app.py",
            "ReservationsScreenV2",
            "reset_session_state",
            {}
        )

        screen = SimpleNamespace(
            _load_request=5,
            _cancellations_in_progress={123},
            clear_widgets=Mock()
        )

        reset(screen)

        self.assertEqual(screen._load_request, 6)
        self.assertEqual(
            screen._cancellations_in_progress, set()
        )
        screen.clear_widgets.assert_called_once()

    def test_central_session_cleanup(self):
        reset = load_method(
            "app.py",
            "MerPlatesApp",
            "clear_session_state",
            {}
        )

        screens = {
            name: Mock()
            for name in (
                "booking", "table_selection",
                "reservations", "profile",
                "login", "register"
            )
        }

        manager = Mock()
        manager.get_screen.side_effect = screens.__getitem__

        reset(SimpleNamespace(manager=manager))

        for name in (
            "booking", "table_selection", "reservations"
        ):
            screens[name].reset_session_state.assert_called_once()

        self.assertEqual(screens["login"].email.text, "")
        self.assertEqual(screens["login"].password.text, "")
        self.assertEqual(screens["register"].email.text, "")
        self.assertEqual(screens["register"].password.text, "")
        self.assertEqual(
            screens["register"].full_name_input.text, ""
        )
        self.assertEqual(
            screens["profile"].name_label.text,
            "MER PLATES MEMBER"
        )
        self.assertEqual(
            screens["profile"].email_label.text,
            "No email available"
        )


if __name__ == "__main__":
    unittest.main()
