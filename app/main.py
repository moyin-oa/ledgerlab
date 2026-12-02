from fastapi import FastAPI, Request, Query, Body, status, HTTPException, Depends 
from fastapi.responses import JSONResponse
from pydantic import BaseModel, AfterValidator, Field
from typing import Annotated
from enum import StrEnum
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.config import settings
from app.database import get_db
from app.routers import account, category


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.include_router(account.router)
app.include_router(category.router)


@app.get("/")
def welcome() -> dict:
    return {"message": "Welcome!"}

@app.get("/health")
def health(db: Annotated[Session, Depends(get_db)]) -> dict:
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok", "database": "ok"}