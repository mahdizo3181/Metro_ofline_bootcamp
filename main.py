from utils import clear_screen


def register_user():
    clear_screen()
    pass


def management_bank_account():
    clear_screen()
    pass

def buy_metro_card():
    clear_screen()
    pass

def register_metro_travel():
    clear_screen()
    buy_metro_card()
    pass

def admin_panel():
    pass

while True:
    register_user()
    management_bank_account()
    register_metro_travel()
    admin_panel()
    exit()