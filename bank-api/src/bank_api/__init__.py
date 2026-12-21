from bank import Bank
from account import BankAccount


if __name__ == "__main__": 
    bank_boston = Bank("Boston")
    try:
        marselo = bank_boston.create_account("Marselo", 4500)
        tito = bank_boston.create_account("Tito", 1500)
        bank_boston.create_account("Chica", 400)
        bank_boston.create_account("Peludo", 2500)
        bank_boston.create_account("TupaGaros", 100)
        bank_boston.create_account("LucasClasico", 400)
        bank_boston.transfer(1, 2, 10)

    except ValueError as e:
        print(e)
    print(bank_boston.list_accounts())
