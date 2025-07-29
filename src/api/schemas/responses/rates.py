# FastAPI
from pydantic import BaseModel


class RateResponse(BaseModel):
    id: str
    month: str
    value: float
