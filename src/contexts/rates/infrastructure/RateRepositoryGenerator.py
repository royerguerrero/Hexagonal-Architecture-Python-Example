# Local
from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate
from src.contexts.rates.domain.RateId import RateId
from src.contexts.rates.domain.RateRepository import RateRepository


class RateRepositoryGenerator(RateRepository):
    def __init__(self):
        self.rates = []

    def search(self, range: "tuple[Month, Month]") -> "list[Rate]":
        rates = []
        start_month, end_month = range[0], range[1]

        rates_amounts = [26.39, 24.50, 22.00]

        year, month = start_month.year, start_month.month
        index = 0
        while year < end_month.year or (year == end_month.year and month <= end_month.month):
            rates.append(
                Rate(
                    id=RateId.nextId(),
                    month=Month(year, month),
                    amount=rates_amounts[index]
                )
            )
            index += 1
            if index >= len(rates_amounts):
                index = 0

            month += 1
            if month > 12:
                month = 1
                year += 1

        return rates

    def find_all(self) -> "list[Rate]":
        """Find all rates in the repository."""
        # For this generator implementation, we'll return a default set of rates
        rates_amounts = [26.39, 24.50, 22.00]
        rates = []
        for year in [2024, 2025]:
            for month in range(1, 13):
                rates.append(
                    Rate(
                        id=RateId.nextId(),
                        month=Month(year, month),
                        amount=rates_amounts[(month - 1) % len(rates_amounts)]
                    )
                )
        return rates

    def find_by_month(self, month: Month) -> "list[Rate]":
        """Find rates for a specific month."""
        rates_amounts = [26.39, 24.50, 22.00]
        return [
            Rate(
                id=RateId.nextId(),
                month=month,
                amount=rates_amounts[(month.month - 1) % len(rates_amounts)]
            )
        ]
