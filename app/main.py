
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.database.base import Base

# Register database models
from app.models import User, Title, Genre, Platform

# Import API routers
from app.routes.platform import router as platform_router
from app.routes.genre import router as genre_router
from app.routes.title import router as title_router
from app.routes.title_genre import router as title_genre_router
from app.routes.title_platform import router as title_platform_router
from app.routes.search import router as search_router
from app.auth.router import router as auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables when the application starts
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="OTT Content Aggregator API",
    lifespan=lifespan
)

# Register API routers
app.include_router(search_router)
app.include_router(title_router)
app.include_router(platform_router)
app.include_router(genre_router)
app.include_router(title_genre_router)
app.include_router(title_platform_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "OTT Content Aggregator API is running"
    }


@app.get("/test-db")
def test_database():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "PostgreSQL connected successfully"
        }

    except Exception as e:
        return {
            "database": "Connection failed",
            "error": str(e)
        }
