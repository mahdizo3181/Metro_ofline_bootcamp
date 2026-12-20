import unittest
from models import Admin,User, BankAccount , SingleTravelCard,CreditCard,CreditTimeCard
from exceptions import *
from datetime import datetime, timedelta

class TestMetronModels(unittest.TestCase):
    def setUp(self):
        self.balance = 5000
        self.wrong_balance = 1000

    def test_create_user_and_admin(self):
        user = User("mahdi")
        self.assertTrue(user.verify_id(user.id))
        self.assertFalse(user.verify_id("123123123123"))
        self.assertEqual(user.bank_account.balance,self.balance)
        self.assertNotEqual(user.bank_account.balance,self.wrong_balance)
        admin = Admin("mahdi" , "12345678")
        self.assertTrue(admin.verify_admin_id(admin.id , "12345678"))
        self.assertFalse(admin.verify_admin_id(admin.id , "123456"))

    def test_bank_account(self):
        bank_account = BankAccount()
        self.assertTrue(bank_account.balance == self.balance)
        self.assertFalse(bank_account.balance == self.wrong_balance)
        with self.assertRaises(InvalidAmountException):
            bank_account.deposit(-1000)
        bank_account.deposit(1000)
        self.assertEqual(bank_account.balance, self.balance + 1000)
        with self.assertRaises(InvalidAmountException):
            bank_account.withdraw(-1000)
        with self.assertRaises(InvalidBalanceException):
            bank_account.withdraw(100000)
        old_back_account_balance = bank_account.balance
        bank_account.withdraw(1000)
        self.assertEqual(bank_account.balance, old_back_account_balance - 1000)

    def test_single_travel_card(self):
        user = User("mahdi")
        card = SingleTravelCard(user.id , "50000")
        self.assertEqual(card.is_active, True)
        card.use_card()
        self.assertEqual(card.is_active, False)

    def test_credit_card(self):
        user = User("mahdi")
        card = CreditCard(user.id , "50000" , 50000)
        with self.assertRaises(InvalidBalanceException):
            card.use_card(100000)
        card.use_card(50000)
        self.assertEqual(card.credit , 0)
        with self.assertRaises(InvalidAmountException):
            card.use_card(-100000)
        with self.assertRaises(InvalidAmountException):
            card.deposit_credit(-100000)
        card.deposit_credit(100000)
        self.assertEqual(card.credit, 100000)

    def test_credit_time_card(self):
        user = User("mahdi")
        expire_time = datetime.now() + timedelta(days=30)
        card = CreditTimeCard(user.id , 50000 , 50000,expire_time)
        with self.assertRaises(InvalidBalanceException):
            card.use_card(100000)
        with self.assertRaises(InvalidAmountException):
            card.deposit_credit(-100000)
        with self.assertRaises(InvalidAmountException):
            card.deposit_credit(-100000)
        card.use_card(50000)
        self.assertEqual(card.credit, 0)
        card.deposit_credit(100000)
        self.assertEqual(card.credit, 100000)
        expire_time2 = datetime.now() + timedelta(days=-30)
        card2 = CreditTimeCard(user.id , 50000 , 50000,expire_time2)
        with self.assertRaises(InvalidCardTimeException):
            card2.use_card(50000)



