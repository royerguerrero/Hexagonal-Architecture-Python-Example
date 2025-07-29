from datetime import date
from typing import List

from pydantic import BaseModel, Field


class Payment(BaseModel):
    day: int = Field(description="Day of payment", ge=1)
    amount: float = Field(description="Payment amount", ge=0)


class RatePeriod(BaseModel):
    from_day: int = Field(description="Day of rate period start", ge=1)
    to_day: int = Field(description="Day of rate period end", ge=1)
    value: float = Field(description="Rate value", ge=0)


class SimulateRequest(BaseModel):
    amount: float = Field(description="Amount to simulate", ge=0, le=100000000)
    term: int = Field(description="Term in days to simulate", ge=1, le=365)
    rates: List[RatePeriod] = Field(
        description="List of rate periods with start day, end day and value", default=[]
    )
    payments: List[Payment] = Field(
        description="List of payments with date and amount", default=[]
    )
