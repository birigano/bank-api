account: dict = {
    "id": 1,
    "holder": "John Doe",
    "balance": 1000
}

def get_balance(account) -> int:
    return account["balance"]

def deposit(account, amount) -> None:
    if amount <= 0:
        raise ValueError("Can't deposit 0 or lower")
    account["balance"] += amount
    
def withdraw(account, amount) -> None:
    if amount <= 0:
        raise ValueError("Can't withdraw 0 or lower")
    if amount > account["balance"]:
        raise ValueError("Account has no founds")
    account["balance"] -= amount

def show_account(account) -> dict:
    return account

def show_menu_options() -> None:
    print("1.Get account balance")
    print("2.Deposit money")
    print("3.Withdraw money")
    print("4.Account details")
    print("5.Exit")

def main():
    while True:
        show_menu_options()
        try:
            option: int = int(input("Select an option: "))
            match option:
                case 1:
                    print("$",get_balance(account))
                case 2:
                    amount = int(input("Select an amount to deposit: $"))
                    deposit(account, amount)
                    print("Deposit successful")
                case 3: 
                    amount = int(input("Select an amount to withdraw: $"))
                    withdraw(account, amount)
                    print("Withdraw successful")
                case 4:
                    print(show_account(account))
                case 5:
                    print("Logging off")
                    break
                case _:
                    print("Not a valid option")
        except ValueError as e:
            print("Error: ", e)

if __name__ == "__main__":
    main()