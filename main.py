import time

from utils import clear_screen
from models import User, SingleTravelCard, CreditCard, CreditTimeCard, Admin, Travel
from utils import load_data, save_data, USERS_FILE, CARDS_FILE, TRAVEL_FILE
from datetime import datetime, timedelta

def get_user_by_id(user_id):
    users_list = load_data(USERS_FILE)
    for user in users_list:
        if user.verify_id(user_id):
           return user, users_list, None
    return None, None, "❌ No user found with this ID."

def get_trip_by_id(trip_id , trip_list):
    for trip in trip_list:
        if trip.verify_travel_id(trip_id):
            return trip, None
    return None , "❌ No trip found with this ID."

def get_user_card_by_id(card_id, user_cards):
    for card in user_cards:
        if card.id == card_id:
            return card, None
    return None, "❌ No card found with this ID."

def check_time(start_time, end_time):
    if not start_time and not end_time:
        return None , None , None
    date_format = '%Y-%m-%d %H:%M'
    start_time = datetime.strptime(start_time, date_format)
    end_time = datetime.strptime(end_time, date_format)
    if start_time < datetime.now():
        return None , None , "⚠️  Start time cannot be in the past."
    if end_time <= start_time:
        return None , None , "⚠️  End time must be after start time."
    return start_time, end_time, None

def get_user_card(user):
    cards = load_data(CARDS_FILE)
    user_cards = [card for card in cards if card.owner_id == user.id]
    if not user_cards:
        print("⚠️  You have no active metro card. Please buy one.")
        time.sleep(2)
        buy_metro_card(user)
        cards = load_data(CARDS_FILE)
        user_cards = [card for card in cards if card.owner_id == user.id]
    print()
    print("🃏 Your cards:")
    print()
    for card in user_cards:
        print(f"  {card}")
    print()
    selected_card = input("🪪 Enter your card ID: ")
    card , error = get_user_card_by_id(selected_card, user_cards)
    if error:
        return None,None,error
    return card,cards ,None

def register_user():
    clear_screen()
    print()
    print("=" * 34)
    print("        📝 User Registration")
    print("=" * 34)
    print()
    full_name = input("👤 Enter your full name: ")
    users_list = load_data(USERS_FILE)
    user = User(full_name)
    users_list.append(user)
    save_data(USERS_FILE, users_list)

    print()
    print("✅ Registration completed successfully.")
    print(f"🪪 Your unique ID: {user.id}")
    print()
    input("↩️  Press Enter to return to the menu.")

def management_bank_account():
    clear_screen()
    print()
    print("=" * 34)
    print("        🏦 Bank Account")
    print("=" * 34)
    print()
    user_id = input("🪪 Enter your unique ID: ")
    user, user_list, error = get_user_by_id(user_id)
    if error:
        print(error)
        input("↩️  Press Enter to return to the menu.")
        return

    print()
    print("📋 Choose one of the options below:")
    print()
    print("  1) 💰 Account balance")
    print("  2) 📥 Deposit")
    print("  3) 📤 Withdraw")
    print()
    choice = input("🔢 Your choice: ")
    bank_account = user.bank_account
    try:
        if choice == "1":
            balance = bank_account.balance
            print(f"💰 Your account balance: {balance}")
        elif choice == "2":
            amount = float(input("💵 Enter the amount: "))
            bank_account.deposit(amount)
            print("✅ Deposit completed successfully.")
        elif choice == "3":
            amount = float(input("💵 Enter the amount: "))
            bank_account.withdraw(amount)
            print("✅ Withdrawal completed successfully.")
        else:
            print("⚠️  Invalid input.")
    except Exception as e:
        print(e)
        input("↩️  Press Enter to return to the menu.")
        return

    save_data(USERS_FILE, user_list)
    input("↩️  Press Enter to return to the menu.")

def buy_metro_card(user):
    clear_screen()
    print()
    print("=" * 34)
    print("        💳 Buy Metro Card")
    print("=" * 34)
    print()
    print("  1) 🎫 Single-trip card — 5,000 Toman")
    print("  2) 💳 Credit card — 20,000 Toman")
    print("  3) ⏳ Timed credit card — 50,000 Toman")
    print()
    choice = input("🔢 Select a card type: ")
    metro_cards = load_data(CARDS_FILE)
    try:
        if choice == "1":
            price = 5000
            user.bank_account.withdraw(price)
            single_metro_card = SingleTravelCard(user.id, price)
            metro_cards.append(single_metro_card)
        elif choice == "2":
            price = 20000
            user.bank_account.withdraw(price)
            credit_metro_card = CreditCard(user.id, price, price)
            metro_cards.append(credit_metro_card)
        elif choice == "3":
            price = 50000
            user.bank_account.withdraw(price)
            expire_time = datetime.now() + timedelta(days=30)
            credit_metro_card = CreditTimeCard(user.id, price, price, expire_time)
            metro_cards.append(credit_metro_card)
        else:
            print("⚠️  Invalid input.")
    except Exception as e:
        print(e)
        input("↩️  Press Enter to return to the menu.")
        return
    save_data(CARDS_FILE, metro_cards)
    print("✅ Metro card purchased successfully.")
    input("↩️  Press Enter to return to the menu.")

def register_metro_travel():
    clear_screen()
    print()
    print("=" * 34)
    print("      🎫 Register Metro Trip")
    print("=" * 34)
    print()
    user_id = input("🪪 Enter your unique ID: ")
    user, user_list, error = get_user_by_id(user_id)
    if error:
        return None ,None,error
    card , cards , error = get_user_card(user)
    if error:
        print(error)
        input("↩️  Press Enter to return to the menu.")
        return
    travel = load_data(TRAVEL_FILE)
    print("-" * 34)
    print("🚇 Scheduled Trips")
    print("-" * 34)
    for t in travel:
        print(f"  {t}")

    travel_id = input("Enter travel ID: ")
    travel , error = get_trip_by_id(travel_id,travel)
    if error:
        print(error)
        return
    try:
        travel.check_travel_time()
        card.use_card(travel.price)
    except Exception as e:
        print(e)
        input("↩️  Press Enter to return to the menu.")
        return
    save_data(CARDS_FILE,cards)
    print("-" * 34)
    print("We wish you a good trip.")
    print("-" * 34)
    input("↩️  Press Enter to return to the menu.")

def admin_panel():
    clear_screen()
    print()
    print("=" * 34)
    print("        ⚙️  Admin Login")
    print("=" * 34)
    print()

    admin_id = input("🪪 Enter admin ID: ")
    password = input("🔑 Enter password: ")

    users_list = load_data(USERS_FILE)
    admin_user = None
    for user in users_list:
        if isinstance(user, Admin) and user.verify_admin_id(admin_id, password):
            admin_user = user

    if not admin_user:
        print()
        print("⚠️  Invalid ID or password.")
        print()
        input("↩️  Press Enter to return to the menu.")
        return

    while True:
        clear_screen()
        print()
        print("=" * 34)
        print("        ⚙️  Admin Panel")
        print("=" * 34)
        print()

        travel = load_data(TRAVEL_FILE)
        print("-" * 34)
        print("🚇 Scheduled Trips")
        print("-" * 34)
        if not travel:
            print("  (No trips registered yet)")
        else:
            for t in travel:
                print(f"  {t}")
        print("-" * 34)
        print()

        print("  1) ➕ Register a new trip")
        print("  2) 📊 View sold cards stats")
        print("  3) ✏️ Edit a trip")
        print("  4) 🚪 Exit admin panel")
        print()

        choice = input("🔢 Enter your choice: ")
        if choice == "1":
            print()
            print("➕ New Trip Details")
            print()
            origin = input("🛤️  Origin station: ")
            destination = input("🛤️  Destination station: ")
            start_time = input("🕒 Start time (YYYY-MM-DD HH:MM): ")
            end_time = input("🕒 End time   (YYYY-MM-DD HH:MM): ")
            price = float(input("💰 Trip price (Toman): "))
            start_time , end_time , error = check_time(start_time, end_time)
            if error:
                continue
            new_travel = Travel(start_time, end_time, origin, destination, price)
            travel.append(new_travel)
            save_data(TRAVEL_FILE, travel)
            print()
            print("✅ Trip registered successfully.")
            print(f"   {new_travel}")
            print()
            input("↩️  Press Enter to continue.")
        elif choice == "2":
            print()
            print("🚧 Sold cards stats")
            print()
            cards = load_data(CARDS_FILE)
            total_price = sum(card.price for card in cards)
            print(f"💳 Total sold cards: {len(cards)}")
            print(f"💰 Total revenue from sold cards: {total_price:,} Toman")
            print()
            input("↩️  Press Enter to continue.")
        elif choice == "3":
            print()
            print("🚧 Edit trip")
            print()
            trip_list = load_data(TRAVEL_FILE)
            for trip in trip_list:
                print(trip)
            trip_id = input("Enter trip ID: ")
            trip,error = get_trip_by_id(trip_id ,trip_list)
            origin = input("🛤️  Origin station: ")
            destination = input("🛤️  Destination station: ")
            start_time = input("🕒 Start time (YYYY-MM-DD HH:MM): ")
            end_time = input("🕒 End time   (YYYY-MM-DD HH:MM): ")
            price = input("💰 Trip price (Toman): ")
            start_time , end_time , error = check_time(start_time, end_time)
            if error:
                continue
            trip.start_time = start_time if start_time else trip.start_time
            trip.end_time = end_time if end_time else trip.end_time
            trip.origin = origin if origin else trip.origin
            trip.destination = destination if destination else trip.destination
            trip.price = float(price) if price else trip.price
            trip_list.remove(trip)
            trip_list.append(trip)
            save_data(TRAVEL_FILE, travel)
            print()
            print("✅ Trip Edited successfully.")
            print(f"   {trip}")
            print()
            input("↩️  Press Enter to continue.")
        elif choice == "4":
            break

def management_card():
    clear_screen()
    print()
    print("=" * 34)
    print("      🎫 Management Metro Card")
    print("=" * 34)
    print()
    print("  1) Buy Card")
    print("  2) Delete Card")
    print("  3) Increase Card Credit")
    choice = input("🔢 Enter your choice: ")
    if choice == "1":
        user_id = input("🪪 Enter your unique ID: ")
        user, user_list, error = get_user_by_id(user_id)
        if error:
            print(error)
            input("↩️  Press Enter to return to the menu.")
            return
        buy_metro_card(user)
    if choice == "2":
        user_id = input("🪪 Enter your unique ID: ")
        user, user_list, error = get_user_by_id(user_id)
        if error:
            return None ,None,error
        card, cards, error = get_user_card(user)
        if error:
            print(error)
            return
        cards.remove(card)
        save_data(CARDS_FILE, cards)
        print("✅ Card deleted successfully.")
        input("↩️  Press Enter to return to the menu.")

    if choice == "3":
        user_id = input("🪪 Enter your unique ID: ")
        user, user_list, error = get_user_by_id(user_id)
        if error:
            return None ,None,error
        card, cards, error = get_user_card(user)
        if error:
            print(error)
            return
        price = int(input("💰 Enter the amount to increase: "))
        if isinstance(card,SingleTravelCard):
            print("⚠️  You cannot increase credit for a single-trip card.")
            return
        try:
            user.bank_account.withdraw(price)
        except Exception as e:
            print(e)
            input("↩️  Press Enter to return to the menu.")
            return
        card.deposit_credit(price)
        save_data(CARDS_FILE, cards)
        print("✅ Card credit increased successfully.")
        input("↩️  Press Enter to return to the menu.")

def main():
    while True:
        clear_screen()
        print()
        print("=" * 34)
        print("    🚇 Metro System — Main Menu")
        print("=" * 34)
        print()
        print("  1) 👤 Register user")
        print("  2) 🏦 Bank account")
        print("  3) 🎫 Register metro trip")
        print("  4) ⚙️  Admin")
        print("  5) Manage metro card")
        print("  6) 🚪 Exit")
        print()
        choice = input("🔢 Enter your choice: ")
        if choice == "1":
            register_user()
        elif choice == "2":
            management_bank_account()
        elif choice == "3":
            register_metro_travel()
        elif choice == "4":
            admin_panel()
        elif choice == "5":
            management_card()
        elif choice == "6":
            print("👋 Goodbye!")
            exit()


if __name__ == "__main__":
    main()


# 🪪 Your unique ID: 51593036-f
#    Use this ID and password to open the admin panel.
#   🚇 [6b88c4] Tehran → Hamedan | 100,000.0 Toman | 2027-01-01 20:20 → 2028-01-01 20:20 | ✅ Active
# ✅ Registration completed successfully.
# 🪪 Your unique ID: 2dbb171c-f
# 4fa53fe2-f