from .account import BankAccount
from .transaction import TransactionType, Transaction
from decimal import Decimal

def _record_transaction(
    account: BankAccount,
    transaction_type: TransactionType,
    amount: Decimal,
    related_account_id: int | None = None
) -> None:
    transaction = Transaction(transaction_type, amount, related_account_id, account.balance)
    account.record_transaction(transaction)