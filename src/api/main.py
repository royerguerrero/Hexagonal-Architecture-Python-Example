# FastAPI
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

# Local
from src.api.dependencies import authenticate, container
from src.api.routers import rates, simulator

app = FastAPI(title="Ray X 🩻", description="Welli API", root_path="/api")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    rates.router,
    dependencies=[
        Depends(authenticate), Depends(container)
    ]
)
app.include_router(simulator.router, dependencies=[Depends(authenticate)])


@app.get("/")
async def index():
    return RedirectResponse(url="/docs")
