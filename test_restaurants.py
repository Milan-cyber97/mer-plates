from cloud import cloud, CloudError
from getpass import getpass

email = input("Enter your email: ").strip()
password = getpass("Enter your password (hidden): ")

try:
    cloud.login(email, password)
    print("\nLogin successful!")

    restaurants = cloud.get_restaurants()

    print("\nRestaurants found:", len(restaurants))

    for restaurant in restaurants:
        print(
            restaurant["id"],
            restaurant["name"],
            "-",
            restaurant["cuisine"]
        )

except CloudError as error:
    print("\nError:", error)
