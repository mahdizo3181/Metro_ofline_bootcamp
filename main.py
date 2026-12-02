import time

from utils import clear_screen
from models import User,SingleTravelCard,CreditCard,CreditTimeCard
from utils import load_data, save_data, USERS_FILE,CARDS_FILE
from datetime import datetime, timedelta

def get_user_by_id(user_id):
    users_list = load_data(USERS_FILE)
    for user in users_list:
        if user.verify_id(user_id):
           return user, users_list, None
    return None, None, "❌ کاربری با این شناسه یافت نشد."

def get_user_card_by_id(card_id,user_cards):
    card_list = load_data(CARDS_FILE)
    for card in user_cards:
        if card.id == card_id:
            return card,None
    return None , "کارتی با این شناسه یافت نشد."

def register_user():
    clear_screen()
    print()
    print("=" * 34)
    print("        📝 ثبت‌نام کاربر")
    print("=" * 34)
    print()
    full_name = input("👤 نام کامل خود را وارد کنید: ")
    users_list = load_data(USERS_FILE)
    user = User(full_name)
    users_list.append(user)
    save_data(USERS_FILE, users_list)

    print()
    print("✅ ثبت‌نام شما با موفقیت انجام شد.")
    print(f"🪪 شناسهٔ یکتای شما: {user.id}")
    print()
    input("↩️  برای بازگشت به منو Enter را بزنید.")


def management_bank_account():
    clear_screen()
    print()
    print("=" * 34)
    print("        🏦 مدیریت حساب بانکی")
    print("=" * 34)
    print()
    user_id = input("🪪 شناسهٔ یکتای خود را وارد کنید: ")
    user, user_list, error = get_user_by_id(user_id)
    if error:
        print(error)
        input("↩️  برای بازگشت به منو Enter را بزنید.")
        return

    print()
    print("📋 یکی از گزینه‌های زیر را انتخاب کنید:")
    print()
    print("  1) 💰 موجودی حساب")
    print("  2) 📥 واریز به حساب")
    print("  3) 📤 برداشت از حساب")
    print()
    choice = input("🔢 انتخاب شما: ")
    bank_account = user.bank_account
    if choice == "1":
        balance = bank_account.balance
        print(f"💰 موجودی حساب شما: {balance}")
    elif choice == "2":
        amount = float(input("💵 مبلغ را وارد کنید: "))
        bank_account.deposit(amount)
        print("✅ واریز به حساب با موفقیت انجام شد.")
    elif choice == "3":
        amount = float(input("💵 مبلغ را وارد کنید: "))
        bank_account.withdraw(amount)
        print("✅ برداشت از حساب با موفقیت انجام شد.")
    else:
        print("⚠️  ورودی نامعتبر است.")

    save_data(USERS_FILE, user_list)
    input("↩️  برای بازگشت به منو Enter را بزنید.")


def buy_metro_card(user):
    clear_screen()
    print()
    print("=" * 34)
    print("خرید کارت مترو")
    print("=" * 34)
    print()
    print("1)کارت تک سفره ۵۰۰۰ هزار تومان")
    print("2)کارت اعتباری ۲۰۰۰۰ هزار تومان")
    print("2)کارت اعتباری زماانی ۵۰۰۰۰ هزار تومان")
    choice = input("نوع کارت خود را انتخاب کنید :")
    metro_cards = load_data(CARDS_FILE)
    if choice == "1":
        price = 5000
        user.bank_account.withdraw(price)
        single_metro_card = SingleTravelCard(user.id,price)
        metro_cards.append(single_metro_card)
    elif choice == "2":
        price = 20000
        user.bank_account.withdraw(price)
        credit_metro_card = CreditCard(user.id,price,price)
        metro_cards.append(credit_metro_card)
    elif choice == "3":
        price = 50000
        user.bank_account.withdraw(price)
        expire_time = datetime.now() + timedelta(days=30)
        credit_metro_card = CreditTimeCard(user.id,price,price,expire_time)
        metro_cards.append(credit_metro_card)
    else:
        print("⚠️  ورودی نامعتبر است.")
    save_data(CARDS_FILE,metro_cards)

def register_metro_travel():
    clear_screen()
    print()
    print("=" * 34)
    print("🎫 ثبت مسافرت مترو")
    print("=" * 34)
    print()
    user_id = input("🪪 شناسهٔ یکتای خود را وارد کنید: ")
    user, user_list, error = get_user_by_id(user_id)
    if error:
        print(error)
        input("↩️  برای بازگشت به منو Enter را بزنید.")
        return
    cards = load_data(CARDS_FILE)
    user_cards = [card for card in cards if card.owner_id == user.id]
    if not user_cards:
        print("شما هیچ کارت متروی فعالی ندارید لطفا کارت خریداری کنید.")
        time.sleep(2)
        buy_metro_card(user)
        cards = load_data(CARDS_FILE)
        user_cards = [card for card in cards if card.owner_id == user.id]
    print("کارت های شما")
    available_card = [f"id:{card.id} - is_active:{card.is_active}"for card in user_cards]
    print(available_card)
    selected_card = input("ایدی کارت خود را وارید کنید :")
    card = get_user_card_by_id(selected_card, user_cards)
    print("لیست سفر های موجود")
    pass


def admin_panel():
    print("🚧 به‌زودی اضافه می‌شود.")
    pass


def main():
    while True:
        clear_screen()
        print()
        print("=" * 34)
        print("    🚇 سامانه مترو — منوی اصلی")
        print("=" * 34)
        print()
        print("  1) 👤 ثبت‌نام کاربر")
        print("  2) 🏦 مدیریت حساب بانکی")
        print("  3) 🎫 ثبت مسافرت مترو")
        print("  4) ⚙️  مدیریت")
        print("  5) 🚪 خروج")
        print()
        choice = input("🔢 گزینهٔ موردنظر را وارد کنید: ")
        if choice == "1":
            register_user()
        elif choice == "2":
            management_bank_account()
        elif choice == "3":
            register_metro_travel()
        elif choice == "4":
            admin_panel()
        elif choice == "5":
            print("👋 خداحافظ!")
            exit()


if __name__ == "__main__":
    main()

#56344bbe-e