import unittest
import json
import io
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from cloud import MerPlatesCloud, CloudError


class TestMerPlatesCloud(unittest.TestCase):

    def setUp(self):
        self.cloud = MerPlatesCloud()
        self.cloud.user = {"id": "test-user"}
        self.cloud.access_token = "test-token"

    def test_initial_session(self):
        client = MerPlatesCloud()
        self.assertIsNone(client.user)
        self.assertIsNone(client.access_token)
        self.assertIsNone(client.refresh_token)

    def test_login_saves_session(self):
        session = {
            "access_token": "new-token",
            "refresh_token": "refresh-token",
            "user": {"id": "test-user"}
        }
        with patch.object(self.cloud, "request",
                          return_value=session) as request:
            self.cloud.login(" test@example.com ", "Test1234")
            request.assert_called_once_with(
                "POST",
                "/auth/v1/token?grant_type=password",
                {"email": "test@example.com",
                 "password": "Test1234"}
            )
            self.assertEqual(self.cloud.access_token, "new-token")
            self.assertEqual(self.cloud.user["id"], "test-user")

    def test_logout_clears_session(self):
        self.cloud.refresh_token = "refresh-token"
        self.cloud.logout()
        self.assertIsNone(self.cloud.user)
        self.assertIsNone(self.cloud.access_token)
        self.assertIsNone(self.cloud.refresh_token)

    def test_short_password_rejected(self):
        with patch.object(self.cloud, "request") as request:
            with self.assertRaisesRegex(CloudError, "at least 8"):
                self.cloud.change_password("123")
            request.assert_not_called()

    def test_password_change_request(self):
        with patch.object(self.cloud, "request") as request:
            self.cloud.change_password("Test1234")
            request.assert_called_once_with(
                "PUT", "/auth/v1/user",
                {"password": "Test1234"},
                authenticated=True
            )

    def test_empty_profile_name_rejected(self):
        with patch.object(self.cloud, "request") as request:
            with self.assertRaisesRegex(CloudError, "full name"):
                self.cloud.save_profile("   ")
            request.assert_not_called()

    def test_profile_upsert(self):
        with patch.object(self.cloud, "request") as request:
            self.cloud.save_profile(" Test User ")
            request.assert_called_once_with(
                "POST",
                "/rest/v1/profiles?on_conflict=id",
                {"id": "test-user", "full_name": "Test User"},
                authenticated=True,
                extra_headers={
                    "Prefer": "resolution=merge-duplicates"
                }
            )

    def test_invalid_restaurant_id(self):
        with patch.object(self.cloud, "request") as request:
            for value in ["1", None, True, 1.5]:
                with self.subTest(value=value):
                    with self.assertRaisesRegex(
                        CloudError, "Invalid restaurant ID"
                    ):
                        self.cloud.get_menu_items(value)
            request.assert_not_called()

    def test_available_tables_request(self):
        with patch.object(self.cloud, "request") as request:
            self.cloud.get_available_tables(
                "1", "2030-01-01", "19:00", "4"
            )
            request.assert_called_once_with(
                "POST",
                "/rest/v1/rpc/get_available_restaurant_tables",
                {
                    "p_restaurant_id": 1,
                    "p_booking_date": "2030-01-01",
                    "p_booking_time": "19:00",
                    "p_guests": 4
                },
                authenticated=True
            )

    def test_booking_includes_phone_number(self):
        with patch.object(self.cloud, "request") as request:
            self.cloud.book_restaurant_table(
                "1", "2", "2030-01-01",
                "19:00", "4", "+447700900123"
            )
            request.assert_called_once_with(
                "POST",
                "/rest/v1/rpc/book_restaurant_table",
                {
                    "p_restaurant_id": 1,
                    "p_table_id": 2,
                    "p_booking_date": "2030-01-01",
                    "p_booking_time": "19:00",
                    "p_guests": 4,
                    "p_phone_number": "+447700900123"
                },
                authenticated=True
            )

    def test_cancel_reservation_request(self):
        with patch.object(self.cloud, "request") as request:
            self.cloud.cancel_reservation("5")
            request.assert_called_once_with(
                "DELETE",
                "/rest/v1/reservations?id=eq.5",
                authenticated=True
            )

    def test_unauthenticated_request_rejected(self):
        self.cloud.logout()
        with patch("cloud.urllib.request.urlopen") as request:
            with self.assertRaisesRegex(CloudError, "log in"):
                self.cloud.get_restaurants()
            request.assert_not_called()

    def test_successful_json_response(self):
        with patch("cloud.urllib.request.urlopen") as request:
            response = request.return_value.__enter__.return_value
            response.read.return_value = b'[{"id": 1}]'
            result = self.cloud.get_restaurants()
            self.assertEqual(result, [{"id": 1}])
            sent = request.call_args.args[0]
            self.assertEqual(sent.get_method(), "GET")
            self.assertEqual(
                sent.get_header("Authorization"),
                "Bearer test-token"
            )

    def test_network_error_handling(self):
        with patch("cloud.urllib.request.urlopen",
                   side_effect=URLError("Offline")):
            with self.assertRaisesRegex(
                CloudError, "Internet connection failed"
            ):
                self.cloud.get_restaurants()

    def test_http_error_handling(self):
        error = HTTPError(
            "https://example.com", 401, "Unauthorized",
            None,
            io.BytesIO(json.dumps({
                "message": "Invalid login credentials"
            }).encode())
        )
        with patch("cloud.urllib.request.urlopen",
                   side_effect=error):
            self.addCleanup(error.close)
            with self.assertRaisesRegex(
                CloudError, "Invalid login credentials"
            ):
                self.cloud.get_restaurants()


if __name__ == "__main__":
    unittest.main()
