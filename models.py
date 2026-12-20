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
            raise InvalidAmountException("Deposit amount cannot be zero or negative.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountException("Withdrawal amount cannot be zero or negative.")
        if amount > self._balance:
            raise InvalidBalanceException("Withdrawal amount exceeds account balance.")
        self._balance -= amount
        return self._balance

class User:
    def __init__(self , full_name):
        self.full_name = full_name
        self.id = str(uuid.uuid1())[:10]
        self.bank_account = BankAccount()

    def verify_id(self, requested_id : str):
        return self.id == requested_id

    def __str__(self):
        return (
            f"👤 User | ID: {self.id} | Name: {self.full_name} | "
            f"Balance: {self.bank_account.balance:,}"
        )

class Admin(User):
    def __init__(self, full_name ,password):
        super().__init__(full_name)
        self.password = password

    def verify_admin_id(self,requested_id:str,password:str):
        return requested_id == self.id and password == self.password

    def __str__(self):
        return f"⚙️  Admin | ID: {self.id} | Name: {self.full_name}"

# e92aa154-f
class MetroCard(ABC):
    def __init__(self ,owner_id ,price=5000):
        self.id = str(uuid.uuid1())[:5]
        self.owner_id = owner_id
        self.price = price
        self.is_active = True

    @abstractmethod
    def use_card(self,travel_cost):
        pass

    def _status_label(self):
        return "Active" if self.is_active else "Inactive"


class SingleTravelCard(MetroCard):
    def __init__(self,owner_id,price):
        super().__init__(owner_id,price)

    def use_card(self,travel_cost=0):
        if not self.is_active:
            raise InvalidCardActivateException()
        self.is_active = False
        return self.is_active

    def __str__(self):
        return (
            f"🎫 Single-trip | ID: {self.id} | "
            f"Price: {self.price:,} | Status: {self._status_label()}"
        )


class CreditCard(MetroCard):
    def __init__(self,owner_id ,price,credit):
        super().__init__(owner_id ,price)
        self.credit = credit

    def use_card(self , travel_cost):
        if travel_cost <= 0:
            raise InvalidAmountException("Travel cost amount cannot be zero or negative.")
        if travel_cost > self.credit:
            raise InvalidBalanceException("Your balance is less than the trip cost.")
        self.credit -= travel_cost
        return self.credit

    def deposit_credit(self, amount):
        if amount <= 0:
            raise InvalidAmountException("Deposit amount cannot be zero or negative.")
        self.credit += amount
        return self.credit

    def __str__(self):
        return (
            f"💳 Credit card | ID: {self.id} | "
            f"Credit: {self.credit:,} | Status: {self._status_label()}"
        )


class CreditTimeCard(MetroCard):
    def __init__(self,owner_id ,price,credit,expire_time):
        super().__init__(owner_id ,price)
        self.expire_time = expire_time
        self.credit = credit

    def use_card(self ,travel_cost):
        if datetime.now() > self.expire_time:
            raise InvalidCardTimeException("Your card has expired and cannot be used.")
        if travel_cost > self.credit:
            raise InvalidBalanceException("Your balance is less than the trip cost.")
        if travel_cost <= 0:
            raise InvalidAmountException("Travel cost amount cannot be zero or negative.")
        self.credit -= travel_cost
        return self.credit

    def deposit_credit(self, amount):
        if amount <= 0:
            raise InvalidAmountException("Deposit amount cannot be zero or negative.")
        self.credit += amount
        return self.credit

    def __str__(self):
        expire = self.expire_time.strftime("%Y-%m-%d %H:%M")
        return (
            f"⏳ Timed credit | ID: {self.id} | "
            f"Credit: {self.credit:,} | Expires: {expire} | "
            f"Status: {self._status_label()}"
        )


class Travel:
    def __init__(self,start_time : datetime,end_time :datetime, origin, destination , price):
        self.id = str(uuid.uuid1())[:6]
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
            raise InvalidTravelActivateException("This trip has ended and is inactive.")

    def __str__(self):
        self.check_status()
        status = "✅ Active" if self.is_active else "❌ Inactive"
        start = self.start_time.strftime("%Y-%m-%d %H:%M")
        end = self.end_time.strftime("%Y-%m-%d %H:%M")
        return (
            f"🚇 [id : {self.id}] {self.origin} → {self.destination} | "
            f"{self.price:,} Toman | {start} → {end} | {status}"
        )

    def verify_travel_id(self,request_id):
        return request_id == self.id
