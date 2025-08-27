# FastAPI
# Built-in
from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query

# Local
from src.api.dependencies import container
from src.api.schemas.requests.rates import ListRatesRequest
# Rates
from src.api.schemas.responses.rates import RateResponse
from src.contexts.rates.application.RateLister import RateLister
# Shared
from src.contexts.shared.infrastructure.DIContainer import DIContainer

router = APIRouter(prefix="/rates")


@router.get("/", response_model=list[RateResponse])
async def list_rates(
    request: Annotated[ListRatesRequest, Query()],
    container: Annotated[DIContainer, Depends(container)]
) -> list[RateResponse]:
    lister = container.get(RateLister)
    rates = lister.list(
        (request.start_year, request.start_month),
        (request.end_year, request.end_month)
    )

    return [
        RateResponse(
            id=rate.id.value,
            month=f'{rate.month.year}-{rate.month.month:02d}',
            amount=rate.amount
        )
        for rate in rates
    ]
