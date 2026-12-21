from account import BankAccount

class Bank:

    def __init__(self, name: str):
        self.name = name
        self._accounts: dict[int, BankAccount] = {}

    def create_account(
        self, 
        holder: str, 
        initial_balance: int = 0
    ) -> BankAccount:
        account = BankAccount(holder, initial_balance)
        self.accounts[account.account_id] = account
        return account

    def get_account(self, account_id: int) -> BankAccount:
        account = self.accounts.get(account_id)
        if account is None:
            raise ValueError("Account not found")
        return account

    def list_accounts(self) -> list[BankAccount]:
        return list(self.accounts.values())

    def transfer(
        self,
        source_id: int,
        destination_id: int,
        amount: int
    ) -> None:
        if source_id == destination_id:
            raise ValueError("Source Id and destination Id can't be equals")
        source_account: BankAccount = self.get_account(source_id)
        destination_account: BankAccount = self.get_account(destination_id)
        source_account.withdraw(amount)
        destination_account.deposit(amount)