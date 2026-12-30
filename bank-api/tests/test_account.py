from decimal import Decimal
from bank_api.account import BankAccount
import pytest
from bank_api.exceptions import InsufficientFundsError, InvalidAmountError, HolderNotFoundError

def test_create_account_with_default_balance():
    account = BankAccount("Marselo")
    assert account.balance == Decimal("0.00")

def test_create_account_with_positive_balance():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    assert account.balance == Decimal("1_000.00")

def test_create_account_with_negative_balance_raises_InvalidAmountError():
    with pytest.raises(InvalidAmountError): 
        account = BankAccount("Marselo", Decimal("-1_000.00"))

def test_create_account_with_float_balance_raises_InvalidAmountError():
    with pytest.raises(InvalidAmountError):
        account = BankAccount("Marselo", 1_000.00)

def test_create_account_with_empty_holder_raises_HolderNotFoundError():
    with pytest.raises(HolderNotFoundError):
        account = BankAccount("", Decimal("1_000.00"))

def test_deposit_valid_ammount_increases_balance():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    account.deposit(Decimal("1_000.00"))
    assert account.balance == Decimal("2_000.00")

def test_deposit_zero_raises_InvalidAmountError():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    with pytest.raises(InvalidAmountError):
        account.deposit(Decimal("0.00"))
    assert account.balance == Decimal("1_000.00")

def test_deposit_infinite_raises_InvalidAmountError():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    with pytest.raises(InvalidAmountError):
        account.deposit(float("inf"))
    assert account.balance == Decimal("1_000.00")

def test_deposit_nan_raises_InvalidAmountError():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    with pytest.raises(InvalidAmountError):
        account.deposit("marmelo")
    assert account.balance == Decimal("1_000.00")

def test_withdraw_valid_ammount_decreases_balance():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    account.withdraw(Decimal("800.00"))
    assert account.balance == Decimal("200.00")

def test_raw_total_ammount_set_balance_to_zero():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    account.withdraw(Decimal("1_000.00"))
    assert account.balance == Decimal("0.00")

def test_withdraw_insufficient_funds_raises_InsufficientFundsError():
    account = BankAccount("Marselo", Decimal("1_000.00"))
    with pytest.raises(InsufficientFundsError):
        account.withdraw(Decimal("2_000.00"))
    assert account.balance == Decimal("1_000.00")