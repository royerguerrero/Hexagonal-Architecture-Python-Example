from typing import List, Dict

from pydantic import BaseModel


class PaymentRecord(BaseModel):
    day: int
    amount: float
    interest: float
    capital: float


class BalanceCalculation(BaseModel):
    total_balance: float
    capital_balance: float
    accumulated_interest: float
    payment_history: List[PaymentRecord]


class SimulateResponse(BaseModel):
    data: Dict[int, BalanceCalculation]
