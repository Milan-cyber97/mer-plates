from cloud import cloud, CloudError
from getpass import getpass

email = input("Enter your email: ").strip()
password = getpass("Enter your password (hidden): ")

try:
    cloud.login(email, password)
    print("\nSUCCESS! Login worked.")
    print("User ID:", cloud.user["id"])
except CloudError as error:
    print("\nLogin error:", error)
