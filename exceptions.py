class BaseMetroException(Exception):
    pass


class InvalidAmountException(BaseMetroException):
    def __init__(self, message = "مبلغ وارد شده معتبر نیست"):
        self.message = message
        super().__init__(self.message)


class InvalidBalanceException(BaseMetroException):
    def __init__(self, message = "موجودی حساب کافی نمیباشد."):
        self.message = message
        super().__init__(self.message)


class InvalidCardTimeException(BaseMetroException):
    def __init__(self, message = "زمان کارت منقضی شده است"):
        self.message = message
        super().__init__(self.message)


class InvalidTravelActivateException(BaseMetroException):
    def __init__(self, message = "سفر شما فعال نمیباشد"):
        self.message = message
        super().__init__(self.message)