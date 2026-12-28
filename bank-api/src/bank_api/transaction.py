from enum import Enum
from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID, uuid4
from datetime import datetime, timezone
from dataclasses import dataclass, field

class TransactionType(Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    TRANSFER_IN = "transfer_in"
    TRANSFER_OUT = "transfer_out"

@dataclass(frozen=True)
class Transaction:
    transaction_type: TransactionType
    amount: Decimal
    related_account_id: int | None
    balance_after: Decimal
    transaction_id: UUID = field(default_factory=uuid4)
    timestamp: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )




"""
transaction_type = TransactionType.DEPOSIT

print(transaction_type.name) -- DEPOSIT
print(transaction_type.value) -- deposit
"""

