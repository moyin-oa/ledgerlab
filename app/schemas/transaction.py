from pydantic import BaseModel, Field, ConfigDict, model_validator
from decimal import Decimal
from datetime import datetime, date as DateValue
from typing import Literal
from typing_extensions import Self


class TransactionCreate(BaseModel):
    account_id: int = Field(gt=0)
    category_id: int | None = Field(default=None, gt=0)
    amount: Decimal = Field(gt=0, max_digits=19, decimal_places=4)
    transaction_type: Literal["income", "expense"] 
    date: DateValue 
    description: str | None = None


class TransactionUpdate(BaseModel):
    account_id: int | None = Field(default=None, gt=0)    
    category_id: int | None = Field(default=None, gt=0)
    amount: Decimal | None = Field(default=None, gt=0, max_digits=19, decimal_places=4)
    transaction_type: Literal["income", "expense"] | None = Field(default=None)
    date: DateValue | None = None
    description: str | None = None

    @model_validator(mode="after")
    def reject_explicit_nulls(self) -> Self:
        not_nullable = {"account_id", "amount", "transaction_type", "date"}
        for field in not_nullable & self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

class TransactionResponse(TransactionCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    import_id: int | None = None
    created_at: datetime 