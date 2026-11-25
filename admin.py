from models import Admin
from utils import save_data,logger,load_data
import sys

file_name = "users.pk "

def create_superuser():
    full_name = input(">> Enter Fullname :")
    password = input(">> Enter Password :")

    if not full_name or not password:
        print("نام کاربری و رمز عبور نمیتواند خالی باشد .")
        return False

    users_list = load_data(file_name)
    admin = Admin(full_name, password)
    users_list.append(admin)
    save_data(file_name,users_list)
    print("ثبت نام شما موفقیت آمیز بود.")
    print(f" شناسه ی یکتای شما برابر است با : {admin.id}")
    print(f"برای ورود به پنل مدیریت از شناسه یکتای خود استفاده کنید.")
    logger.info(f"مدیر {full_name}با موفقیت ایجاد شد")



if sys.argv[1] == "createsuperuser":
    create_superuser()

#  شناسه ی یکتای شما برابر است با : 8270f002-e