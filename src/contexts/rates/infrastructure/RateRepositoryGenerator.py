# Local
from src.contexts.rates.domain.Month import Month
from src.contexts.rates.domain.Rate import Rate
from src.contexts.rates.domain.RateId import RateId
from src.contexts.rates.domain.RateRepository import RateRepository


class RateRepositoryGenerator(RateRepository):
    def __init__(self):
        self.rates = []

    def search(self, range: tuple[Month, Month]) -> list[Rate]:
        rates = []
        start_month, end_month = range[0], range[1]

        rates_values = [26.39, 24.50, 22.00]

        year, month = start_month.year, start_month.month
        index = 0
        while year < end_month.year or (year == end_month.year and month <= end_month.month):
            rates.append(
                Rate(
                    id=RateId.nextId(),
                    month=Month(year, month),
                    value=rates_values[index]
                )
            )
            index += 1
            if index >= len(rates_values):
                index = 0

            month += 1
            if month > 12:
                month = 1
                year += 1

        return rates
