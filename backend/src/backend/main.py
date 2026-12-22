import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import accounts, expenses, health
from backend.env import settings

app = FastAPI(title="Expenses API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "X-Account-Id"],
)

app.include_router(accounts.router, prefix="/api")
app.include_router(expenses.router, prefix="/api")
app.include_router(health.router, prefix="/api")


if __name__ == "__main__":
    uvicorn.run(app, host=settings.backend_host, port=settings.backend_port)
