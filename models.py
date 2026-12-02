import uuid
from abc import abstractmethod, ABC
from datetime import datetime
from exceptions import *

class BankAccount:
    def __init__(self):
        self._balance = 5000

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountException("مبلغ واریزی نمیتواند صفر یا کوچیک تر از صفر باشد.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountException("مبلغ برداشت نمیتواند صفر یا کوچیک تر از صفر باشد.")
        if amount > self._balance:
            raise InvalidBalanceException("مبلغ برداشت بیشتر از موجدی حساب است.")
        self._balance -= amount
        return self._balance

class User:
    def __init__(self , full_name):
        self.full_name = full_name
        self.id = str(uuid.uuid1())[:10]
        self.bank_account = BankAccount()

    def verify_id(self, requested_id : str):
        return self.id == requested_id

class Admin(User):
    def __init__(self, full_name ,password):
        super().__init__(full_name)
        self.password = password

    def verify_id(self,requested_id : str,password : str):
        return requested_id == self.id and password == self.password

class MetroCard(ABC):
    def __init__(self ,owner_id ,price=5000):
        self.id = str(uuid.uuid1())[:5]
        self.owner_id = owner_id
        self.price = price
        self.is_active = True

    @abstractmethod
    def use_card(self):
        pass


class SingleTravelCard(MetroCard):
    def __init__(self,owner_id,price):
        super().__init__(owner_id,price)

    def use_card(self):
        self.is_active = False
        return self.is_active


    def __str__(self):
        return f"بلیط تک سفره شما با آیدی : {self.id}"


class CreditCard(MetroCard):
    def __init__(self,owner_id ,price,credit):
        super().__init__(owner_id ,price)
        self.credit = credit

    def use_card(self , travel_cost):
        if travel_cost > self.credit:
            raise InvalidBalanceException("موجودی شما کمتر از هزینه سفر است")
        self.credit -= travel_cost
        return self.credit

    def deposit_credit(self, amount):
        if amount <= 0:
            raise InvalidAmountException("مبلغ واریزی نمیتواند صفر یا کوچیک تر از صفر باشد.")
        self.credit += amount
        return self.credit

class CreditTimeCard(MetroCard):
    def __init__(self,owner_id ,price,credit,expire_time):
        super().__init__(owner_id ,price)
        self.expire_time = expire_time
        self.credit = credit

    def use_card(self ,travel_cost):
        if datetime.now > self.expire_time:
            raise InvalidCardTimeException("کارت شما منقظی شده است و قابل استفاده نیست.")
        if travel_cost > self.credit:
            raise InvalidBalanceException("موجودی شما کمتر از هزینه سفر است")
        self.credit -= travel_cost
        return self.credit

    def deposit_credit(self, amount):
        if amount <= 0:
            raise InvalidAmountException("مبلغ واریزی نمیتواند صفر یا کوچیک تر از صفر باشد.")
        self.credit += amount
        return self.credit

class Travel:
    def __init__(self,start_time : datetime,end_time :datetime, origin, destination , price):
        self.start_time = start_time
        self.end_time = end_time
        self.is_active = True
        self.origin = origin
        self.destination = destination
        self.price = price

    def check_status(self):
        if datetime.now() >= self.end_time:
            self.is_active = False
        return self.is_active

    def check_travel_time(self):
        if not self.is_active:
            raise InvalidTravelActivateException("این سفر به پایان رسیده و غیرفعال است.")

    def __str__(self):
        self.check_status()
        is_active = "فعال" if self.is_active else "غیرفعال"
        return f"{self.origin} -> {self.destination} -> {self.price} | {self.start_time} -> {self.end_time} | {is_active}"

