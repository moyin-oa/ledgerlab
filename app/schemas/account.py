
from pydantic import BaseModel, Field, ConfigDict, model_validator
from decimal import Decimal
from typing_extensions import Self


class AccountCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    opening_balance: Decimal = Field(default=Decimal("0"), max_digits=19, decimal_places=4)

class AccountUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    opening_balance: Decimal | None = Field(default=None, max_digits=19, decimal_places=4)

    @model_validator(mode="after")
    def reject_explicit_nulls(self) -> Self:
        not_nullable = {"name", "opening_balance"}
        for field in not_nullable & self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

class AccountResponse(AccountCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int