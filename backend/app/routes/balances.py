
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.routes.auth import get_current_user
from app.schemas.balance import (
    MemberBalanceResponse,
    SuggestedPaymentResponse
)
from app.services import balance_service


router = APIRouter(tags=["Balances"])


@router.get(
    "/groups/{group_id}/balances",
    response_model=list[MemberBalanceResponse]
)
def get_group_balances(
    group_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return balance_service.calculate_group_balances(
        db, group_id, current_user
    )


@router.get(
    "/groups/{group_id}/suggested-payments",
    response_model=list[SuggestedPaymentResponse]
)
def get_suggested_payments(
    group_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    balances = balance_service.calculate_group_balances(
        db, group_id, current_user
    )

    return balance_service.generate_suggested_payments(
        balances
    )
