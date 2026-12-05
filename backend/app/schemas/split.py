
from decimal import Decimal
from typing import Annotated, Literal, Union

from pydantic import BaseModel, Field, ConfigDict


class EqualSplitRequest(BaseModel):
    split_type: Literal["equal"]
    participant_ids: list[int] = Field(min_length=1)


class ExactAllocation(BaseModel):
    user_id: int = Field(gt=0)
    amount_paise: int = Field(ge=0)


class ExactSplitRequest(BaseModel):
    split_type: Literal["exact"]
    allocations: list[ExactAllocation] = Field(min_length=1)


class PercentageAllocation(BaseModel):
    user_id: int = Field(gt=0)
    percentage: Decimal = Field(gt=0, le=100)


class PercentageSplitRequest(BaseModel):
    split_type: Literal["percentage"]
    allocations: list[PercentageAllocation] = Field(min_length=1)


SplitRequest = Annotated[
    Union[
        EqualSplitRequest,
        ExactSplitRequest,
        PercentageSplitRequest
    ],
    Field(discriminator="split_type")
]


class SplitResponse(BaseModel):
    id: int
    expense_id: int
    user_id: int
    amount_paise: int

    model_config = ConfigDict(from_attributes=True)
