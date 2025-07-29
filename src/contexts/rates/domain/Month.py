# Built-in
from dataclasses import dataclass


@dataclass(frozen=True)
class Month:
    year: int
    month: int

    def __post_init__(self):
        if self.year < 1900:
            raise ValueError("Year must be greater than 1900")
        if self.month < 1 or self.month > 12:
            raise ValueError("Month must be between 1 and 12")

    def __gt__(self, other: "Month") -> bool:
        return (self.year, self.month) > (other.year, other.month)

    def __lt__(self, other: "Month") -> bool:
        return (self.year, self.month) < (other.year, other.month)

    def __eq__(self, other: "Month") -> bool:
        return (self.year, self.month) == (other.year, other.month)

    def __ne__(self, other: "Month") -> bool:
        return (self.year, self.month) != (other.year, other.month)
