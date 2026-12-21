class BankAccount:

    _next_id = 1

    def __init__(self, holder: str, balance: int = 0):
        self.account_id = BankAccount._next_id
        self.holder = holder
        self._balance = balance
        if holder is None or not holder.strip():
            raise ValueError("Holder can't be empty")
        if balance < 0:
            raise ValueError("Balance can't be lower than zero")
        BankAccount._next_id += 1

    @property
    def balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")
        self._balance += amount
        print(f"${amount} deposited correctly")

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Withdraw amount must be greater than zero")
        if amount > self._balance:
            raise ValueError("Can't withdraw an amount greater than account balance")
        self._balance -= amount
        print(f"${amount} withdrawn correctly")

    def __str__(self) -> str:
        return f"[{self.account_id}] {self.holder}: ${self._balance}"