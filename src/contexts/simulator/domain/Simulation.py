# Local
# Built-in
from dataclasses import dataclass
from typing import Any, Dict, List

from src.contexts.simulator.domain.Payment import Payment
from src.contexts.simulator.domain.RatePeriod import RatePeriod
from src.contexts.simulator.domain.SimulationId import SimulationId


@dataclass
class Simulation:
    id: SimulationId
    amount: float
    term: int
    rates: list[RatePeriod]
    payments: list[Payment]

    @staticmethod
    def create(amount: float, term: int, rates: list[dict], payments: list[dict]) -> "Simulation":
        return Simulation(
            id=SimulationId.nextId(),
            amount=amount,
            term=term,
            rates=[RatePeriod(**rate) for rate in rates],
            payments=[Payment(**payment) for payment in payments]
        )

    def get_balance(self, target_day: int) -> dict:
        """
        Calculate credit balance state for any given day
        Returns: balance, capital, accumulated_interest, payment_history
        """
        events = self._create_events_list()

        current_balance = self.amount
        current_capital = self.amount
        accumulated_interest = 0
        current_rate = None
        current_daily_rate = None
        last_day = 1
        payment_history = []

        for event in events:
            if event["day"] > target_day:
                break

            if current_daily_rate is not None:
                days_elapsed = event["day"] - last_day
                if days_elapsed > 0:
                    current_balance = current_balance * \
                        ((1 + current_daily_rate) ** days_elapsed)

            if event["type"] == "rate_change":
                current_rate = event["value"]
                current_daily_rate = self._tem_to_daily_rate(current_rate)

            elif event["type"] == "payment":
                payment_amount = event["amount"]

                # Calculate current accumulated interest
                current_accumulated_interest = current_balance - current_capital

                # Apply payment (interest first, then capital)
                if payment_amount >= current_accumulated_interest:
                    # Payment covers all interest + some capital
                    to_interest = current_accumulated_interest
                    to_capital = payment_amount - current_accumulated_interest

                    # Update balances
                    accumulated_interest = 0
                    current_capital -= to_capital
                    current_balance = current_capital
                else:
                    # Payment only covers part of interest
                    to_interest = payment_amount
                    to_capital = 0

                    accumulated_interest = current_accumulated_interest - payment_amount
                    current_balance = current_capital + accumulated_interest

                payment_history.append({
                    "day": event["day"],
                    "amount": payment_amount,
                    "interest": to_interest,
                    "capital": to_capital
                })

            last_day = event["day"]

        # Handle case where target_day is after last processed event
        if target_day > last_day and current_daily_rate is not None:
            days_elapsed = target_day - last_day
            current_balance = current_balance * \
                ((1 + current_daily_rate) ** days_elapsed)
            accumulated_interest = current_balance - current_capital

        return {
            "total_balance": round(current_balance, 2),
            "capital_balance": round(current_capital, 2),
            "accumulated_interest": round(current_balance - current_capital, 2),
            "payment_history": payment_history
        }
    def _tem_to_daily_rate(self, tem: float) -> float:
        """Convert monthly effective rate (TEM) to daily rate"""
        return (1 + tem) ** (1/30) - 1

    def _create_events_list(self) -> List[Dict[str, Any]]:
        """Create sorted list of all events (payments and rate changes)"""
        events = []

        # Add rate changes
        for rate in self.rates:
            events.append({
                "day": rate.from_day,
                "type": "rate_change",
                "value": rate.value
            })

        # Add payments
        for payment in self.payments:
            events.append({
                "day": payment.day,
                "type": "payment",
                "amount": payment.amount
            })

        # Sort by day
        events.sort(key=lambda x: x["day"])
        return events

