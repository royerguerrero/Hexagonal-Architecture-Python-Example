# Local
from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate
from src.contexts.rates.domain.RateRepository import RateRepository


class RateLister:
    def __init__(self, rate_repository: RateRepository):
        self.rate_repository = rate_repository

    def list(self, start_date: (int, int), end_date: (int, int)) -> list[Rate]:
        start_date = Month(start_date[0], start_date[1])
        end_date = Month(end_date[0], end_date[1])

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date")

        return self.rate_repository.search([start_date, end_date])

    def list_all(self) -> "list[Rate]":
        """List all rates from the repository."""
        return self.rate_repository.find_all()

    def list_by_month(self, month: Month) -> "list[Rate]":
        """List rates for a specific month."""
        return self.rate_repository.find_by_month(month)
