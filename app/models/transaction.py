
#import modules we need
from sqlalchemy import String, Text, Numeric, Date, DateTime, ForeignKey, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional
from decimal import Decimal
from datetime import datetime, date as DateValue
from app.database import Base          #this is from the declarative base model defined in app/database.py

#create the Transaction table 
#id is a primary key
#account_id is a foreign key referencing accounts.id in Accounts table. Its child rows will also be deleted (CASCADE) on deletion.
#category_id is an optional (NULL) foreign key referencing categories.id in Categories table. Its child rows set to NULL on deletion.
#import_id is an optional (NULL) foreign key referencing imports_record.id in ImportsRecord table. Its child rows will also be deleted (CASCADE) on deletion.
#amount is represented as a python decimal and SQL Numeric with presision 19 and scale 4, defaulted to 0.
#transaction_type is a VARCHAR and contains a constraint to check that the type is either an income or an expense
#date is represented as a pythone datetime and SQL DATE
#desc is optional (NULL) data represented as a python string and SQL TEXT
#created_at is a datetime set to a timezone, defaulting to the current time

#account is an ORM relationship to access Transaction.account
#category is an ORM relationship to access Transaction.category
#imports_record is an ORM relationship to access Transaction.imports_record


class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(primary_key=True)
    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id", ondelete="CASCADE"), index=True)
    category_id: Mapped[Optional[int]] = mapped_column(ForeignKey("categories.id", ondelete="SET NULL"), index=True)
    import_id: Mapped[Optional[int]] = mapped_column(ForeignKey("imports_record.id", ondelete="CASCADE"), index=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(19, 4), CheckConstraint("amount > 0", name="check_positive_amount"))
    transaction_type: Mapped[str] = mapped_column(String(10), CheckConstraint("transaction_type IN ('income', 'expense')", name="check_transaction_type"))
    date: Mapped[DateValue] = mapped_column(Date, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

   
    account: Mapped["Account"] = relationship(back_populates="transactions")
    category: Mapped[Optional["Category"]] = relationship(back_populates="transactions")
    imports_record: Mapped[Optional["ImportRecord"]] = relationship(back_populates="transactions")

    def __repr__(self) -> str:
        return f"Transaction(id={self.id!r}, account_id={self.account_id!r}, category_id={self.category_id!r}, import_id={self.import_id!r}, ammount={self.amount!r}, type={self.transaction_type!r}, date={self.date!r}, description={self.description!r}, created_at={self.created_at!r})"