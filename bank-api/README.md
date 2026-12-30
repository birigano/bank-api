Business rules
Account creation
- Account IDs must be unique and generated automatically by the bank.
- The account holder cannot have an empty name.
- The initial balance cannot be negative.
- An initial balance of zero is allowed.
Deposits and withdrawals
- Amounts must be greater than zero.
- Withdrawals cannot exceed the available balance.
- Failed operations must not modify the balance.
Transfers
- Both accounts must exist.
- The source and destination accounts must be different.
- The amount must be greater than zero.
- The source account must have sufficient funds.
- If validation fails, neither account's balance should change.
Important: Reuse your existing deposit() and withdraw() methods when implementing transfers. Avoid duplicating business logic.

File	    Responsibility
account.py	Individual account operations
bank.py	    Account management and transfers
main.py	    User interaction and application entry point
---
uv run pytest tests/test_account.py -v

-instalar pytest
uv add --dev pytest
uv run pytest --version

-En el .toml agregar
[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

-para correr los tests
cd python-banco/bank-api
uv run pytest 


