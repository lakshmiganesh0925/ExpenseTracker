
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.routes.auth import get_current_user
from app.schemas.settlement import (
    SettlementCreate,
    SettlementResponse
)
from app.services import settlement_service


router = APIRouter(tags=["Settlements"])


@router.post(
    "/groups/{group_id}/settlements",
    response_model=SettlementResponse,
    status_code=201
)
def create_settlement(
    group_id: int,
    data: SettlementCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return settlement_service.record_settlement(
        db, group_id, current_user, data
    )


@router.get(
    "/groups/{group_id}/settlements",
    response_model=list[SettlementResponse]
)
def get_settlements(
    group_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return settlement_service.get_settlement_history(
        db, group_id, current_user
    )
