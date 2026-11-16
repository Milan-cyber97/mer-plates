from cloud import cloud, CloudError
from getpass import getpass
from datetime import date, timedelta

email = input("Enter your email: ").strip()
password = getpass("Enter your password (hidden): ")

try:
    cloud.login(email, password)
    print("\nLogin successful!")

    restaurants = cloud.get_restaurants()
    restaurant = next(
        r for r in restaurants
        if r["name"] == "The Golden Table"
    )

    booking_date = (date.today() + timedelta(days=1)).isoformat()

    cloud.create_reservation(
        restaurant_id=restaurant["id"],
        booking_date=booking_date,
        booking_time="19:00",
        guests=2
    )

    print("\nSUCCESS! Booking saved to Supabase.")
    print("Restaurant:", restaurant["name"])
    print("Date:", booking_date)
    print("Time: 19:00")
    print("Guests: 2")

    bookings = cloud.get_reservations()
    print("\nYour reservations:", len(bookings))

    for booking in bookings:
        print(
            "Booking ID:", booking["id"],
            "| Date:", booking["booking_date"],
            "| Time:", booking["booking_time"],
            "| Guests:", booking["guests"]
        )

except CloudError as error:
    print("\nError:", error)
