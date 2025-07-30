# Local
# Build-in
from dataclasses import dataclass

from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.RateId import RateId


@dataclass
class Rate:
    id: RateId
    month: Month
    amount: float

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Rate amount must be non-negative")
        if self.amount == 0:
            raise ValueError("Rate amount must be greater than zero")

    def __str__(self) -> str:
        return f"Rate(id={self.id}, month={self.month}, amount={self.amount})"

    def __eq__(self, other: "Rate") -> bool:
        if not isinstance(other, Rate):
            return False
        return (self.id == other.id and 
                self.month == other.month and 
                self.amount == other.amount)
