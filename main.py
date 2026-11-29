from utils import clear_screen
from models import User
from utils import load_data, save_data, USERS_FILE


def get_user_by_id(user_id):
    users_list = load_data(USERS_FILE)
    for user in users_list:
        if user.verify_id(user_id):
           return user, users_list, None
    return None, None, "کاربری با این شناسه یافت نشد."


def register_user():
    clear_screen()
    print()
    print("=" * 34)
    print("           ثبت‌نام کاربر")
    print("=" * 34)
    print()
    full_name = input("نام کامل خود را وارد کنید: ")
    users_list = load_data(USERS_FILE)
    user = User(full_name)
    users_list.append(user)
    save_data(USERS_FILE, users_list)

    print()
    print("ثبت‌نام شما با موفقیت انجام شد.")
    print(f"شناسهٔ یکتای شما: {user.id}")
    print()
    input("برای بازگشت به منو Enter را بزنید.")


def management_bank_account():
    clear_screen()
    print()
    print("=" * 34)
    print("         مدیریت حساب بانکی")
    print("=" * 34)
    print()
    user_id = input("شناسهٔ یکتای خود را وارد کنید: ")
    user, user_list, error = get_user_by_id(user_id)
    if error:
        print(error)
        input("برای بازگشت به منو Enter را بزنید.")
        return

    print()
    print("یکی از گزینه‌های زیر را انتخاب کنید:")
    print()
    print("  1) موجودی حساب")
    print("  2) واریز به حساب")
    print("  3) برداشت از حساب")
    print()
    choice = input("انتخاب شما: ")
    bank_account = user.bank_account
    if choice == "1":
        balance = bank_account.balance
        print(f"موجودی حساب شما: {balance}")
    elif choice == "2":
        amount = float(input("مبلغ را وارد کنید: "))
        bank_account.deposit(amount)
        print("واریز به حساب با موفقیت انجام شد.")
    elif choice == "3":
        amount = float(input("مبلغ را وارد کنید: "))
        bank_account.withdraw(amount)
        print("برداشت از حساب با موفقیت انجام شد.")
    else:
        print("ورودی نامعتبر است.")

    save_data(USERS_FILE, user_list)
    input("برای بازگشت به منو Enter را بزنید.")


def buy_metro_card():
    clear_screen()
    pass


def register_metro_travel():
    print("به‌زودی اضافه می‌شود.")
    # clear_screen()
    # buy_metro_card()
    pass


def admin_panel():
    print("به‌زودی اضافه می‌شود.")
    pass


def main():
    while True:
        clear_screen()
        print()
        print("=" * 34)
        print("      سامانه مترو — منوی اصلی")
        print("=" * 34)
        print()
        print("  1) ثبت‌نام کاربر")
        print("  2) مدیریت حساب بانکی")
        print("  3) ثبت مسافرت مترو")
        print("  4) مدیریت")
        print("  5) خروج")
        print()
        choice = input("گزینهٔ موردنظر را وارد کنید: ")
        if choice == "1":
            register_user()
        elif choice == "2":
            management_bank_account()
        elif choice == "3":
            register_metro_travel()
        elif choice == "4":
            admin_panel()
        elif choice == "5":
            exit()


if __name__ == "__main__":
    main()