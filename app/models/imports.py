
#import modules we need
from sqlalchemy import String, DateTime, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import List
from app.database import Base          #this is from the declarative base model defined in app/database.py

#create the ImportRecord table 
#id is a primary key
#account_id is a foreign key referencing accounts.id in Accounts table. Its child rows will also be deleted (CASCADE) on deletion.
#filename is a VARCHAR
#file_hash is a VARCHAR. it has a composite unique constraint with account_id so no two files are imported to the same account
#imported_at is a datetime set to a timezone, defaulting to the current time
#account is an ORM relationship to access ImportRecord.account
#transactions is an ORM relationship to access ImportRecord.transactions 

class ImportRecord(Base):
    __tablename__ = "imports_record"
    __table_args__ = (UniqueConstraint("account_id", "file_hash", name="unique_account_file_hash"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id", ondelete="CASCADE"))
    filename: Mapped[str] = mapped_column(String(255))
    file_hash: Mapped[str] = mapped_column(String(64))
    imported_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    account: Mapped["Account"] = relationship(back_populates="imports_records")
    transactions: Mapped[List["Transaction"]] = relationship(back_populates="imports_record", cascade="all, delete", passive_deletes=True)
    def __repr__(self) -> str:
        return f"ImportRecord(id={self.id!r}, account_id={self.account_id!r}, filename={self.filename!r}, file_hash={self.file_hash!r}, imported_at={self.imported_at!r})"