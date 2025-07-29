# Local
# Build-in
from dataclasses import dataclass

from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.RateId import RateId


@dataclass
class Rate:
    id: RateId
    month: Month
    value: float
