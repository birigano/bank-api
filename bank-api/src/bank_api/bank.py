from account import BankAccount
from decimal import Decimal
from transaction import TransactionType
from exceptions import InvalidTransferError, AccountNotFoundError
from helpers import _record_transaction

class Bank:

    def __init__(self, name: str):
        self.name = name
        self._accounts: dict[int, BankAccount] = {}

    def create_account(
        self, 
        holder: str, 
        initial_balance: Decimal = Decimal("0.00")
    ) -> BankAccount:
        account = BankAccount(holder, initial_balance)
        self._accounts[account.account_id] = account
        return account

    def get_account(self, account_id: int) -> BankAccount:
        account = self._accounts.get(account_id)
        if account is None:
            raise AccountNotFoundError("Account not found")
        return account

    def list_accounts(self) -> list[BankAccount]:
        print("Cantidad cuentas: ", len(self._accounts))
        return list(self._accounts.values())

    def deposit(self, account_id: int, amount: Decimal) -> None:
        account = self.get_account(account_id)
        account.deposit(amount)
        _record_transaction(account, 
                            TransactionType.DEPOSIT, 
                            amount
                            )
        # transaction = Transaction(
        #     transaction_type=TransactionType.DEPOSIT, 
        #     amount=amount, 
        #     balance_after=account.balance,
        #     related_account_id= None
        #     )
        # account.record_transaction(transaction)

    def withdraw(self, account_id: int, amount: Decimal) -> None:
        account = self.get_account(account_id)
        account.withdraw(amount)
        _record_transaction(account, 
                            TransactionType.WITHDRAWAL,
                            amount 
                            )

        # transaction = Transaction(
        #     transaction_type=TransactionType.WITHDRAWAL, 
        #     amount=amount, 
        #     related_account_id= None,
        #     balance_after=account.balance,
        #     )
        # account.record_transaction(transaction)

    def transfer(
        self,
        source_id: int,
        destination_id: int,
        amount: Decimal
    ) -> None:
        if source_id == destination_id:
            raise InvalidTransferError("Source Id and destination Id can't be equals")
        
        source_account: BankAccount = self.get_account(source_id)
        destination_account: BankAccount = self.get_account(destination_id)

        source_account.withdraw(amount)
        destination_account.deposit(amount)

        _record_transaction(
            source_account, 
            TransactionType.TRANSFER_OUT, 
            amount, 
            destination_account.account_id
            )
        _record_transaction(
            destination_account, 
            TransactionType.TRANSFER_IN, 
            amount, 
            source_account.account_id
            )

        # transaction_out = Transaction(
        #     transaction_type=TransactionType.TRANSFER_OUT, 
        #     amount=amount, 
        #     balance_after=source_account.balance,
        #     related_account_id=destination_account.account_id
        #     )
        # source_account.record_transaction(transaction_out)

        # transaction_in = Transaction(
        #     transaction_type=TransactionType.TRANSFER_IN, 
        #     amount=amount, 
        #     balance_after=destination_account.balance,
        #     related_account_id=source_account.account_id
        #     )
        # destination_account.record_transaction(transaction_in)

        