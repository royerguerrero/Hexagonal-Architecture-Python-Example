# Local
# Build-ins
from abc import ABC, abstractmethod

from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate


class RateRepository(ABC):
    @abstractmethod
    def search(self, range: "tuple[Month, Month]") -> "list[Rate]":
        raise NotImplementedError

    @abstractmethod
    def find_all(self) -> "list[Rate]":
        """Find all rates in the repository."""
        raise NotImplementedError

    @abstractmethod
    def find_by_month(self, month: Month) -> "list[Rate]":
        """Find rates for a specific month."""
        raise NotImplementedError
