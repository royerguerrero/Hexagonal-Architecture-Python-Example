import pytest

from src.contexts.simulator.domain.Simulation import Simulation


class TestSimulation:
    initial_capital = 2_000_000
    term = 9
    rates = [
        {
            "from_day": 1,
            "to_day": 30,
            "value": 0.2639,
        },
        {
            "from_day": 31,
            "to_day": 60,
            "value": 0.2450,
        },
        {
            "from_day": 61,
            "to_day": 90,
            "value": 0.2200
        },
    ]
    payments = [
        {"day": 15, "amount": 200_000},
        {"day": 30, "amount": 150_000},
        {"day": 45, "amount": 300_000},
        {"day": 60, "amount": 250_000},
        {"day": 75, "amount": 180_000}
    ]

    @pytest.mark.parametrize("day, expected_balance", [
        (15, {
            "total_balance": 2_030_981.29,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 30_981.29,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00}
            ]
        }),
        (30, {
            "total_balance": 2_133_296.34,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 133_296.34,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00}
            ]
        }),
        (37, {
            "total_balance": 2_246_339.96,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 246_339.96,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00}
            ]
        }),
        (45, {
            "total_balance": 2_081_518.59,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 81_518.59,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00},
                {"day": 45, "amount": 300_000,
                    "interest": 300_000.00, "capital": 0.00}
            ]
        }),
        (60, {
            "total_balance": 2_072_549.45,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 72_549.45,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00},
                {"day": 45, "amount": 300_000,
                    "interest": 300_000.00, "capital": 0.00},
                {"day": 60, "amount": 250_000,
                    "interest": 250_000.00, "capital": 0.00}
            ]
        }),
        (75, {
            "total_balance": 2_110_754.07,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 110_754.07,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00},
                {"day": 45, "amount": 300_000,
                    "interest": 300_000.00, "capital": 0.00},
                {"day": 60, "amount": 250_000,
                    "interest": 250_000.00, "capital": 0.00},
                {"day": 75, "amount": 180_000,
                    "interest": 180_000.00, "capital": 0.00}
            ]
        }),
        (90, {
            "total_balance": 2_331_404.08,
            "capital_balance": 2_000_000.00,
            "accumulated_interest": 331_404.08,
            "payment_history": [
                {"day": 15, "amount": 200_000,
                    "interest": 200_000.00, "capital": 0.00},
                {"day": 30, "amount": 150_000,
                    "interest": 150_000.00, "capital": 0.00},
                {"day": 45, "amount": 300_000,
                    "interest": 300_000.00, "capital": 0.00},
                {"day": 60, "amount": 250_000,
                    "interest": 250_000.00, "capital": 0.00},
                {"day": 75, "amount": 180_000,
                    "interest": 180_000.00, "capital": 0.00}
            ]
        })
    ])

    def test_simulation(self, day, expected_balance):
        simulation = Simulation.create(
            amount=self.initial_capital,
            term=self.term,
            rates=self.rates,
            payments=self.payments
        )


        assert simulation.get_balance(day) == expected_balance
