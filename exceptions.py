class BaseMetroException(Exception):
    pass


class InvalidAmountException(BaseMetroException):
    def __init__(self, message="Invalid amount entered."):
        self.message = message
        super().__init__(self.message)


class InvalidBalanceException(BaseMetroException):
    def __init__(self, message="Insufficient account balance."):
        self.message = message
        super().__init__(self.message)


class InvalidCardTimeException(BaseMetroException):
    def __init__(self, message="Card has expired."):
        self.message = message
        super().__init__(self.message)

class InvalidCardActivateException(BaseMetroException):
    def __init__(self, message="Your card is not active."):
        self.message = message
        super().__init__(self.message)

class InvalidTravelActivateException(BaseMetroException):
    def __init__(self, message="Your trip is not active."):
        self.message = message
        super().__init__(self.message)
