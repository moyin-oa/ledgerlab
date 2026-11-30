
#import modules we need
from sqlalchemy import String, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app.database import Base          #this is from the declarative base model defined in app/database.py

#create the Category table 
#id is a primary key
#name is a VARCHAR and is a unique value
#category_type is a VARCHAR and contains a constraint to check that the type is either an income or an expense
#transactions is an ORM relationship to access Category.transactions

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    category_type: Mapped[str] = mapped_column(String(10), CheckConstraint("category_type IN ('income', 'expense')", name="check_category_type"))

    transactions: Mapped[List["Transaction"]] = relationship(back_populates="category", passive_deletes=True)
    def __repr__(self) -> str:
        return f"Category(id={self.id!r}, name={self.name!r}, category_type={self.category_type!r})"