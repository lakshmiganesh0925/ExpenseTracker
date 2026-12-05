
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.routes.auth import get_current_user
from app.schemas.split import SplitRequest, SplitResponse
from app.services import split_service


router = APIRouter(tags=["Expense Splits"])


@router.post(
    "/expenses/{expense_id}/splits",
    response_model=list[SplitResponse]
)
def create_splits(
    expense_id: int,
    request: SplitRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return split_service.create_expense_splits(
        db,
        expense_id,
        current_user,
        request
    )


@router.get(
    "/expenses/{expense_id}/splits",
    response_model=list[SplitResponse]
)
def get_splits(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return split_service.get_splits_for_expense(
        db,
        expense_id,
        current_user
    )
