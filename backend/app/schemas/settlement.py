
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class SettlementCreate(BaseModel):
    paid_by: int = Field(gt=0)
    received_by: int = Field(gt=0)
    amount_paise: int = Field(gt=0)


class SettlementResponse(BaseModel):
    id: int
    group_id: int
    paid_by: int
    received_by: int
    amount_paise: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
