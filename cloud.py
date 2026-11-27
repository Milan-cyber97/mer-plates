
import ssl
import certifi
import json
import urllib.request
import urllib.error
from urllib.parse import urlencode

SUPABASE_URL = "https://kcyecrrtkussstpaddyt.supabase.co"
SUPABASE_KEY = "sb_publishable_4e9Lb59AC2-DimHtPkTZOQ_wRm_QqH-"


class CloudError(Exception):
    pass


class MerPlatesCloud:
    def __init__(self):
        self.access_token = None
        self.refresh_token = None
        self.user = None

    def request(self, method, path, data=None, authenticated=False, extra_headers=None):
        if "PASTE_YOUR" in SUPABASE_KEY:
            raise CloudError("Please add your Supabase publishable key.")

        headers = {
            "apikey": SUPABASE_KEY,
            "Content-Type": "application/json",
        }
        if extra_headers:
            headers.update(extra_headers)
        if authenticated:
            if not self.access_token:
                raise CloudError("Please log in first.")
            headers["Authorization"] = "Bearer " + self.access_token

        body = json.dumps(data).encode("utf-8") if data is not None else None
        req = urllib.request.Request(
            SUPABASE_URL + path,
            data=body,
            headers=headers,
            method=method,
        )
        try:
            context = ssl.create_default_context(cafile=certifi.where())
            with urllib.request.urlopen(
                req, timeout=20, context=context
            ) as response:
                content = response.read().decode("utf-8")
                return json.loads(content) if content else None
        except urllib.error.HTTPError as error:
            message = error.read().decode("utf-8")
            try:
                details = json.loads(message)
                message = (
                    details.get("msg")
                    or details.get("message")
                    or details.get("error_description")
                    or details.get("error")
                    or message
                )
            except ValueError:
                pass
            raise CloudError(str(message)) from error
        except urllib.error.URLError as error:
            raise CloudError(
                "Internet connection failed: " + str(error.reason)
            ) from error

    def get_available_tables(
        self, restaurant_id, booking_date, booking_time, guests
    ):
        return self.request(
            "POST",
            "/rest/v1/rpc/get_available_restaurant_tables",
            {
                "p_restaurant_id": int(restaurant_id),
                "p_booking_date": booking_date,
                "p_booking_time": booking_time,
                "p_guests": int(guests),
            },
            authenticated=True,
        )

    def book_restaurant_table(
        self, restaurant_id, table_id,
        booking_date, booking_time, guests, phone_number
    ):
        return self.request(
            "POST",
            "/rest/v1/rpc/book_restaurant_table",
            {
                "p_restaurant_id": int(restaurant_id),
                "p_table_id": int(table_id),
                "p_booking_date": booking_date,
                "p_booking_time": booking_time,
                "p_guests": int(guests),
                "p_phone_number": phone_number,
            },
            authenticated=True,
        )

    def get_restaurant_tables(self, restaurant_id):
        restaurant_id = int(restaurant_id)
        return self.request(
            "GET",
            "/rest/v1/restaurant_tables"
            "?restaurant_id=eq." + str(restaurant_id)
            + "&is_active=eq.true"
            + "&select=id,restaurant_id,table_number,capacity,is_active"
            + "&order=id.asc",
            authenticated=True,
        )

    def get_menu_items(self, restaurant_id):
        if not isinstance(restaurant_id, int) or isinstance(
            restaurant_id, bool
        ):
            raise CloudError("Invalid restaurant ID.")

        return self.request(
            "GET",
            "/rest/v1/menu_items"
            "?restaurant_id=eq." + str(restaurant_id)
            + "&select=id,name,description,category,price,image_url,is_available"
            + "&order=category.asc,name.asc",
            authenticated=True,
        )

    def register(self, email, password, full_name):
        redirect_url = (
            SUPABASE_URL.rstrip("/")
            + "/functions/v1/email-confirmation"
        )

        signup_path = "/auth/v1/signup?" + urlencode({
            "redirect_to": redirect_url
        })

        result = self.request(
            "POST",
            signup_path,
            {
                "email": email.strip(),
                "password": password,
                "data": {"full_name": full_name.strip()},
            },
        )

        self._save_session(result)
        if self.access_token:
            self.save_profile(full_name)
        return result
    def login(self, email, password):
        result = self.request(
            "POST",
            "/auth/v1/token?grant_type=password",
            {
                "email": email.strip(),
                "password": password,
            },
        )
        self._save_session(result)
        return result

    def _save_session(self, result):
        if not isinstance(result, dict):
            return
        self.access_token = result.get("access_token")
        self.refresh_token = result.get("refresh_token")
        self.user = result.get("user")

    def save_profile(self, full_name):
        if not self.user:
            raise CloudError("Please log in first.")

        name = full_name.strip()
        if not name:
            raise CloudError("Please enter your full name.")

        return self.request(
            "POST",
            "/rest/v1/profiles?on_conflict=id",
            {
                "id": self.user["id"],
                "full_name": name,
            },
            authenticated=True,
            extra_headers={"Prefer": "resolution=merge-duplicates"},
        )

    def update_full_name(self, full_name):
        name = full_name.strip()

        if not name:
            raise CloudError("Please enter your full name.")

        if not self.user:
            raise CloudError("Please log in first.")

        result = self.request(
            "PUT",
            "/auth/v1/user",
            {"data": {"full_name": name}},
            authenticated=True,
        )

        if isinstance(result, dict):
            self.user = result
        else:
            self.user.setdefault(
                "user_metadata", {}
            )["full_name"] = name

        try:
            self.save_profile(name)
        except CloudError as error:
            raise CloudError(
                "Your account name was updated, but the "
                "profile table could not be synced: "
                + str(error)
            ) from error

        return result

    def change_password(self, new_password):
        if not self.user or not self.access_token:
            raise CloudError("Please log in first.")

        if len(new_password) < 8:
            raise CloudError(
                "Use a password with at least 8 characters."
            )

        return self.request(
            "PUT",
            "/auth/v1/user",
            {"password": new_password},
            authenticated=True,
        )

    def get_restaurants(self):
        return self.request(
            "GET",
            "/rest/v1/restaurants?select=*&order=id.asc",
            authenticated=True,
        )

    def get_reservations(self):
        return self.request(
            "GET",
            "/rest/v1/reservations?select=*&order=booking_date.asc,booking_time.asc",
            authenticated=True,
        )

    def create_reservation(
        self, restaurant_id, booking_date, booking_time, guests
    ):
        if not self.user:
            raise CloudError("Please log in first.")

        return self.request(
            "POST",
            "/rest/v1/reservations",
            {
                "user_id": self.user["id"],
                "restaurant_id": int(restaurant_id),
                "booking_date": booking_date,
                "booking_time": booking_time,
                "guests": int(guests),
            },
            authenticated=True,
        )

    def cancel_reservation(self, reservation_id):
        query = urlencode({
            "id": "eq." + str(int(reservation_id))
        })
        return self.request(
            "DELETE",
            "/rest/v1/reservations?" + query,
            authenticated=True,
        )

    def logout(self):
        self.access_token = None
        self.refresh_token = None
        self.user = None


cloud = MerPlatesCloud()
