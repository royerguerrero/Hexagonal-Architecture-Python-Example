from typing import Annotated

from fastapi import APIRouter, Body, Depends

from src.api.dependencies import container
from src.api.schemas.requests.simulator import SimulateRequest
from src.api.schemas.responses.simulator import SimulateResponse

from src.contexts.shared.infrastructure.DIContainer import DIContainer
from src.contexts.simulator.application.Simulator import Simulator

router = APIRouter(
    prefix="/simulator",
)


@router.post("/payment_plan", response_model=SimulateResponse)
async def simulate_payment_plan(
    request: Annotated[SimulateRequest, Body()],
    container: Annotated[DIContainer, Depends(container)]
):
    try:
        simulator = container.get(Simulator)

        simulation_balances = simulator.simulate(
            request.amount,
            request.term,
            [r.__dict__ for r in request.rates],
            [p.__dict__ for p in request.payments]
        )

        return SimulateResponse(data=simulation_balances)
    except ValueError as e:
        # Domain validation errors should return 500 (internal server error)
        # as they indicate invalid business logic
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=str(e))
