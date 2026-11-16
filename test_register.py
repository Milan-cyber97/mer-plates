from cloud import cloud, CloudError
from getpass import getpass

email = input("Enter your email address: ").strip()
name = input("Enter your full name: ").strip()
password = getpass("Create a password (hidden): ")

try:
    cloud.register(email, password, name)
    print("\nSUCCESS! Registration request sent.")
    print("Check your email for a confirmation link.")
except CloudError as error:
    print("\nRegistration error:", error)
