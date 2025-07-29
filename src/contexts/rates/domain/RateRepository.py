# Local
# Build-ins
from abc import ABC, abstractmethod

from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate


class RateRepository(ABC):
    @abstractmethod
    def search(self, range: tuple[Month, Month]) -> list[Rate]:
        raise NotImplementedError
