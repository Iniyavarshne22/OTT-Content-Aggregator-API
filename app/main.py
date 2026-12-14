
from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.database.base import Base

# Register all database models
from app.models import User, Title, Genre, Platform

app = FastAPI(title="OTT Content Aggregator API")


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
