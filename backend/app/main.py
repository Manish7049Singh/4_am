from fastapi import FastAPI
from sqlalchemy import text

from app.db.session import engine, Base
from app.db import base

from app.api.v1.router import api_router


app = FastAPI(
    title="College ERP API"
)

# Create tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(api_router)


@app.get("/")
def root():
    return {
        "message": "College ERP Backend Running"
    }


@app.get("/db-test")
def db_test():
    with engine.connect() as connection:
        connection.execute(
            text("SELECT 1")
        )

    return {
        "database": "connected successfully"
    }
