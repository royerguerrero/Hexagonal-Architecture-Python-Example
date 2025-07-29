from typing import TypedDict

from src.contexts.rates.domain.RateRepository import RateRepository
from src.contexts.simulator.domain.Simulation import Simulation


class Payment(TypedDict):
    day: int
    amount: float


class RatePeriod(TypedDict):
    from_day: int
    to_day: int
    value: float


class Simulator:
    def __init__(self, rate_repository: RateRepository):
        self.rate_repository = rate_repository

    def simulate(self, amount: float, term: int, rates: list[RatePeriod], payments: list[Payment]) -> dict:
        simulation: Simulation = Simulation.create(
            amount=amount,
            term=term,
            rates=rates,
            payments=payments
        )

        return {payment["day"]: simulation.get_balance(payment["day"]) for payment in payments}
