from models import Admin
from utils import save_data, logger, load_data, USERS_FILE
import sys


def create_superuser():
    full_name = input(">> Enter Fullname: ")
    password = input(">> Enter Password: ")

    if not full_name or not password:
        print("Username and password cannot be empty.")
        return False

    users_list = load_data(USERS_FILE)
    admin = Admin(full_name, password)
    users_list.append(admin)
    save_data(USERS_FILE, users_list)
    print("Registration completed successfully.")
    print(f"Your unique ID: {admin.id}")
    print("Use your unique ID to log in to the admin panel.")
    logger.info(f"Admin {full_name} created successfully.")


if sys.argv[1] == "createsuperuser":
    create_superuser()

# Your unique ID: 8270f002-e
# b4d8f954-f admin
