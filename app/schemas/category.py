from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Literal
from typing_extensions import Self


class CategoryCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    category_type: Literal["income", "expense"]

class CategoryUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    category_type: Literal["income", "expense"] | None = Field(default=None)

    @model_validator(mode="after")
    def reject_explicit_nulls(self) -> Self:
        not_nullable = {"name", "category_type"}
        for field in not_nullable & self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

class CategoryResponse(CategoryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int