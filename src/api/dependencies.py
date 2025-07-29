# Build-ins
from typing import Annotated

# FastAPI
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

# Local
from src.contexts.rates.application.RateLister import RateLister
from src.contexts.rates.domain import RateRepository
from src.contexts.rates.infrastructure.RateRepositoryGenerator import \
    RateRepositoryGenerator
from src.contexts.shared.infrastructure.DIContainer import DIContainer
from src.contexts.simulator.application.Simulator import Simulator


async def authenticate(token: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())]):
    if token.credentials != "TOP_SECRET":
        raise HTTPException(status_code=400, detail="X-Token header invalid")


async def container():
    container = DIContainer()

    # Register repositories
    container.register(
        RateRepository,
        lambda: RateRepositoryGenerator(),
        singleton=True
    )

    container.register(
        RateLister,
        lambda: RateLister(container.get(RateRepository)),
    )

    container.register(
        Simulator,
        lambda: Simulator(container.get(RateRepository)),
    )

    return container
