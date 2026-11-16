from cloud import cloud, CloudError
from getpass import getpass

email = input("Enter your email: ").strip()
password = getpass("Enter your password (hidden): ")

try:
    cloud.login(email, password)
    print("\nLogin successful!")

    bookings = cloud.get_reservations()

    booking = next(
        (b for b in bookings if b["id"] == 1),
        None
    )

    if booking is None:
        print("Booking ID 1 was not found.")
    else:
        confirm = input("Cancel booking ID 1? (yes/no): ")

        if confirm.lower() == "yes":
            cloud.cancel_reservation(1)

            remaining = cloud.get_reservations()
            if any(b["id"] == 1 for b in remaining):
                print("Cancellation could not be verified.")
            else:
                print("\nSUCCESS! Booking cancelled.")
                print("Remaining bookings:", len(remaining))
        else:
            print("Cancellation skipped.")

except CloudError as error:
    print("\nError:", error)
