from bank_api.exceptions import AccountNotFoundError, InvalidTransferError, InsufficientFundsError
import pytest
from bank_api.bank import Bank
from decimal import Decimal
from bank_api.transaction import Transaction, TransactionType



def test_create_multiple_accounts_with_unique_ID():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    marmelo = bank_boston.create_account("Marmelo", Decimal("2_000.00"))
    assert marselo.account_id != marmelo.account_id

def test_retrieve_existing_account():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    account = bank_boston.get_account(marselo.account_id)
    assert marselo == account

def test_retreive_non_existing_account_raises_AccountNotFoundError():
    bank_boston = Bank("Boston")
    with pytest.raises(AccountNotFoundError):
        account = bank_boston.get_account(100)

def test_successful_deposit():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    bank_boston.deposit(marselo.account_id, Decimal("100.00"))
    assert marselo.balance == Decimal("1_100.00")

def test_successful_withdraw():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    bank_boston.withdraw(marselo.account_id, Decimal("100.00"))
    assert marselo.balance == Decimal("900.00")

def test_successful_transfer():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    marmelo = bank_boston.create_account("Marmelo", Decimal("2_000.00"))
    bank_boston.transfer(marmelo.account_id, marselo.account_id, Decimal("600.00"))
    assert marselo.balance == Decimal("1_600.00")

def test_transfer_to_non_existing_account_no_balance_changes():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    with pytest.raises(AccountNotFoundError):
        bank_boston.transfer(marselo.account_id, 88, Decimal("500.00"))
    assert marselo.balance == Decimal("1_000.00")

def test_transfer_to_same_account_raises_InvalidTransferError():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    with pytest.raises(InvalidTransferError):
        bank_boston.transfer(marselo.account_id, marselo.account_id, Decimal("200.00"))
    assert marselo.balance == Decimal("1_000.00")

def test_transfer_with_insufficient_funds_no_balance_or_history_changes():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    marmelo = bank_boston.create_account("Marmelo", Decimal("2_000.00"))
    transfer_hist_prev_marselo = marselo.get_transactions()
    transfer_hist_prev_marmelo = marmelo.get_transactions()
    with pytest.raises(InsufficientFundsError):
        bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("1_500.00"))
    transfer_hist_post_marselo = marselo.get_transactions()
    transfer_hist_post_marmelo = marmelo.get_transactions()
    assert transfer_hist_prev_marselo == transfer_hist_post_marselo and transfer_hist_prev_marmelo == transfer_hist_post_marmelo

def test_filter_transaction_history_correct_transaction_types():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    marmelo = bank_boston.create_account("Marmelo", Decimal("2_000.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    transactions_out = marselo.get_transactions_by_type(TransactionType.TRANSFER_OUT)
    assert isinstance(transactions_out[0], Transaction)

def test_clear_returned_transaction_list_original_is_preserved():
    bank_boston = Bank("Boston")
    marselo = bank_boston.create_account("Marselo", Decimal("1_000.00"))
    marmelo = bank_boston.create_account("Marmelo", Decimal("2_000.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    bank_boston.transfer(marselo.account_id, marmelo.account_id, Decimal("150.00"))
    cleared_list = marselo.get_transactions().clear()
    original_list = marselo.get_transactions()
    assert cleared_list != original_list


