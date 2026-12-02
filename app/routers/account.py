from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated
from app.database import get_db
from app.services import account as acct_services
from app.schemas import account as acct_schemas


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
)

DBSession = Annotated[Session, Depends(get_db)]

@router.get("", response_model=list[acct_schemas.AccountResponse])
def read_accounts(db: DBSession):
    return acct_services.get_accounts(db)

@router.get("/{account_id}", response_model=acct_schemas.AccountResponse)
def read_account(db: DBSession, account_id: int):
    try:
        return acct_services.get_account(db, account_id)
    except acct_services.AccountNotFound:
        raise HTTPException(status_code=404, detail="Account not found")

@router.post("", response_model=acct_schemas.AccountResponse, status_code=201)
def create_account(db: DBSession, account_details: acct_schemas.AccountCreate):
    try:
        return acct_services.create_account(db, account_details)
    except acct_services.AccountNameAlreadyExists:
        raise HTTPException(status_code=409, detail="An account with this name already exists")


@router.patch("/{account_id}", response_model=acct_schemas.AccountResponse)
def update_account(db: DBSession, account_id: int, account_details: acct_schemas.AccountUpdate):
    try:
        return acct_services.update_account(db, account_id, account_details)
    except acct_services.AccountNotFound:
        raise HTTPException(status_code=404, detail="Account not found")
    except acct_services.AccountNameAlreadyExists:
        raise HTTPException(status_code=409, detail="An account with this name already exists")
    

@router.delete("/{account_id}", status_code=204)
def delete_account(db: DBSession, account_id: int):
    try:
        acct_services.delete_account(db, account_id)
    except acct_services.AccountNotFound:
        raise HTTPException(status_code=404, detail="Account not found")

