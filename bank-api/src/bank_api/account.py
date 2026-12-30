from decimal import Decimal
from .exceptions import HolderNotFoundError, InvalidAmountError, InsufficientFundsError
from .transaction import Transaction, TransactionType

class BankAccount:
    _next_id = 1

    def __init__(self, holder: str, balance: Decimal = Decimal("0.00")):
        self.account_id = BankAccount._next_id
        self.holder = holder
        self._balance = balance
        self._transactions:list[Transaction] = []
        if holder is None or not holder.strip():
            raise HolderNotFoundError("Holder not found")
        if (
            not isinstance(self._balance, Decimal) 
            or not self._balance.is_finite() 
            or self._balance < 0
           ):
            raise InvalidAmountError("Balance must be a finite Decimal and greater than zero")
        BankAccount._next_id += 1

    @property
    def balance(self) -> Decimal:
        return self._balance

    def deposit(self, amount: Decimal) -> None:
        if (
            not isinstance(amount, Decimal) 
            or not amount.is_finite() 
            or amount <= 0
        ):
            raise InvalidAmountError(
                "Deposit amount must be a finite Decimal and greater than zero"
                )
        self._balance += amount

    def withdraw(self, amount: Decimal) -> None:
        if (
            not isinstance(amount, Decimal) 
            or not amount.is_finite() 
            or amount <= 0
        ):
            raise InvalidAmountError(
                "Withdraw must be a finite Decimal and greater than zero"
                )
        if amount > self._balance:
            raise InsufficientFundsError("Insufficient funds")
        self._balance -= amount

    def get_transactions(self) -> list[Transaction]:
        return self._transactions.copy()

    def get_transactions_by_type(
        self,
        transaction_type: TransactionType
    ) -> list[Transaction]:
        return [t for t in self._transactions if t.transaction_type == transaction_type]

    def record_transaction(self, transaction: Transaction) -> None:
        self._transactions.append(transaction)

    def __str__(self) -> str:
        return f"[{self.account_id}] {self.holder}: ${self._balance}"