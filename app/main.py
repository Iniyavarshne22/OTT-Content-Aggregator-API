
from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.database.base import Base

# Register all database models
from app.models import User, Title, Genre, Platform
from app.routes.platform import router as platform_router
from app.routes.genre import router as genre_router
from app.routes.title_genre import router as title_genre_router
from app.routes.title_platform import router as title_platform_router

from app.routes.title import router as title_router
from app.routes.search import router as search_router
app = FastAPI(title="OTT Content Aggregator API")
app.include_router(platform_router)
app.include_router(title_router)
app.include_router(genre_router)
app.include_router(title_genre_router)
app.include_router(title_platform_router)
app.include_router(search_router)



@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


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
