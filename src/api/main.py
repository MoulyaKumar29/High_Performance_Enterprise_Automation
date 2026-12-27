
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.database.db import create_tables
from src.config import settings
from src.api.tasks import router as task_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    await create_tables()

    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="High Performance Enterprise Automation System",
    lifespan=lifespan
)


# Register Task Management Routes
app.include_router(task_router)


@app.get("/")
async def home():

    return {
        "message": "Welcome to High Performance Enterprise Automation System",
        "status": "Running"
    }


@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "src.api.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
