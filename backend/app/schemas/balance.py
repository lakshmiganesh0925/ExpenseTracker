
from pydantic import BaseModel


class MemberBalanceResponse(BaseModel):
    user_id: int
    total_paid_paise: int
    total_owed_paise: int
    net_balance_paise: int


class SuggestedPaymentResponse(BaseModel):
    paid_by: int
    received_by: int
    amount_paise: int
