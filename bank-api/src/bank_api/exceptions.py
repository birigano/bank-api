class BankError(Exception):
    pass


class InsufficientFundsError(BankError):
    pass


class AccountNotFoundError(BankError):
    pass


class InvalidAmountError(BankError):
    pass


class InvalidTransferError(BankError):
    pass

class HolderNotFoundError(BankError):
    pass
