from .bank import Bank
from .transaction import TransactionType
from decimal import Decimal
from .exceptions import BankError

if __name__ == "__main__": 
    ...    
"""    bank_boston = Bank("Boston")
    try:
        marselo = bank_boston.create_account("Marselo", Decimal("4500.00"))
        tito = bank_boston.create_account("Tito", Decimal ("1500.00"))
        bank_boston.create_account("Chica", Decimal("400.00"))
        bank_boston.create_account("Peludo", Decimal("2500.98"))
        bank_boston.create_account("TupaGaros", Decimal("100.89"))
        bank_boston.create_account("LucasClasico", Decimal("400.44"))
        bank_boston.transfer(1, 2, Decimal("100.00"))
        bank_boston.transfer(2, 1, Decimal("300.00"))
        bank_boston.transfer(1, 2, Decimal("200.77"))

    except BankError as e:
        print(e)
        print("pupqmem")

    print("\n")
    print("\n")
    print(bank_boston.get_account(2).get_transactions())
    print("\n")
    print(bank_boston.get_account(2).get_transactions_by_type(TransactionType.TRANSFER_IN))"""