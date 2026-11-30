
#import modules we need
from sqlalchemy import String, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from decimal import Decimal
from typing import List
from app.database import Base          #this is from the declarative base model defined in app/database.py

#create the Account table 
#id is a primary key
#name is a VARCHAR and is a unique value
#opening_balance is represented as a python decimal and SQL Numeric with presision 19 and scale 4, defaulted to 0.
#imports_records is an ORM relationship to access Account.imports_records
#transactions is an ORM relationship to access Account.transactions


class Account(Base):
    __tablename__ = "accounts"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    opening_balance: Mapped[Decimal] = mapped_column(Numeric(19, 4), server_default="0")

    imports_records: Mapped[List["ImportRecord"]] = relationship(back_populates="account", cascade="all, delete", passive_deletes=True)
    transactions: Mapped[List["Transaction"]] = relationship(back_populates="account", cascade="all, delete", passive_deletes=True)
    def __repr__(self) -> str:
        return f"Account(id={self.id!r}, name={self.name!r}, opening_balance={self.opening_balance!r})"