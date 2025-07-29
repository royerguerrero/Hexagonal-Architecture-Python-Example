# Built-in
from dataclasses import dataclass


@dataclass(frozen=True)
class RatePeriod:
    from_day: int
    to_day: int
    value: float

    def __post_init__(self):
        if self.from_day < 1:
            raise ValueError("From day must be greater than 0")
        if self.to_day < 1:
            raise ValueError("To day must be greater than 0")
        if self.value < 0:
            raise ValueError("Value must be greater than 0")
        if self.from_day > self.to_day:
            raise ValueError("From day must be less than to day")
