from datetime import date
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class ExpenseInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    date: date
    vendor: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    note: str | None = None


class ExpenseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account_id: int
    date: date
    vendor: str
    amount: Decimal
    note: str | None
