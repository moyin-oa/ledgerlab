from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.schemas import account as acct_schemas
from app.models import account as acct_model


class AccountNameAlreadyExists(Exception):
    pass

class AccountNotFound(Exception):
    pass

def create_account(db: Session, account_details: acct_schemas.AccountCreate) -> acct_model.Account:
    new_account = acct_model.Account(**account_details.model_dump())
    db.add(new_account)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if exc.orig.sqlstate == "23505":
            raise AccountNameAlreadyExists(account_details.name) from exc
        raise        
    db.refresh(new_account)
    return new_account

def get_accounts(db: Session) -> list[acct_model.Account]: 
    all_accounts = db.scalars(select(acct_model.Account).order_by(acct_model.Account.id)).all()
    return list(all_accounts)

def get_account(db: Session, account_id: int) -> acct_model.Account:    
    requested_account = db.get(acct_model.Account, account_id)
    if requested_account is None:
        raise AccountNotFound(account_id)
    return requested_account

def update_account(db: Session, account_id: int, account_details: acct_schemas.AccountUpdate) -> acct_model.Account:   
    requested_account = get_account(db, account_id)
    for key, value in account_details.model_dump(exclude_unset=True).items():
        setattr(requested_account, key, value)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        if exc.orig.sqlstate == "23505":
            raise AccountNameAlreadyExists(account_details.name) from exc
        raise
    db.refresh(requested_account)
    return requested_account


def delete_account(db: Session, account_id: int) -> None:        
    requested_account = get_account(db, account_id)
    try:
        db.delete(requested_account)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
   


