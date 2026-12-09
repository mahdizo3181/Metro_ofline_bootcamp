from models import Admin
from utils import save_data, logger, load_data, USERS_FILE
import sys


def create_superuser():
    print()
    print("=" * 34)
    print("     ⚙️  Create Superuser")
    print("=" * 34)
    print()

    full_name = input("👤 Full name: ")
    password = input("🔑 Password: ")

    if not full_name or not password:
        print()
        print("⚠️  Full name and password cannot be empty.")
        return False

    users_list = load_data(USERS_FILE)
    admin = Admin(full_name, password)
    users_list.append(admin)
    save_data(USERS_FILE, users_list)

    print()
    print("✅ Superuser created successfully.")
    print(f"🪪 Your unique ID: {admin.id}")
    print("   Use this ID and password to open the admin panel.")
    print()
    logger.info(f"Admin {full_name} created successfully.")


if sys.argv[1] == "createsuperuser":
    create_superuser()

# Your unique ID: 8270f002-e
# b4d8f954-f admin
