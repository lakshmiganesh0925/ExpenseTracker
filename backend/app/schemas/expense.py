
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=2, max_length=255)

    paid_by: int = Field(gt=0)

    total_amount_paise: int = Field(gt=0)

    split_type: Literal["equal", "exact", "percentage"] = "equal"


class ExpenseUpdate(BaseModel):
    description: str | None = Field(
        default=None,
        min_length=2,
        max_length=255
    )

    paid_by: int | None = Field(default=None, gt=0)

    total_amount_paise: int | None = Field(default=None, gt=0)

    split_type: Literal["equal", "exact", "percentage"] | None = None


class ExpenseResponse(BaseModel):
    id: int
    group_id: int
    paid_by: int
    description: str
    total_amount_paise: int
    split_type: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
