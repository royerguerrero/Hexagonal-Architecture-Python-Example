# Built-in
from dataclasses import dataclass


@dataclass(frozen=True)
class Payment:
    day: int
    amount: float

    def __eq__(self, other: "Payment") -> bool:
        return self.day == other.day and self.amount == other.amount
