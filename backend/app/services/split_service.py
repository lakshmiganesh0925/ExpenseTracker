
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import (
    expense_repository,
    group_repository,
    split_repository
)
from app.strategies import get_split_strategy


def create_expense_splits(
    db: Session,
    expense_id: int,
    current_user,
    request
):
    expense = expense_repository.get_expense_by_id(
        db, expense_id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    # The person making the request must belong to the group.
    membership = group_repository.get_membership(
        db, expense.group_id, current_user.id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    # Validate that all selected participants belong to this group.
    if request.split_type == "equal":
        participant_ids = request.participant_ids
    else:
        participant_ids = [
            item.user_id for item in request.allocations
        ]

    if len(participant_ids) != len(set(participant_ids)):
        raise HTTPException(
            status_code=422,
            detail="Duplicate participants are not allowed"
        )

    for user_id in participant_ids:
        participant = group_repository.get_membership(
            db, expense.group_id, user_id
        )

        if not participant:
            raise HTTPException(
                status_code=422,
                detail=f"User {user_id} is not a member of this group"
            )

    # Calculate shares using the selected strategy.
    strategy = get_split_strategy(request.split_type)

    try:
        split_data = strategy.calculate(
            expense.total_amount_paise,
            request.model_dump()
        )
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    # Final safety check before writing to the database.
    if sum(item["amount_paise"] for item in split_data) != expense.total_amount_paise:
        raise HTTPException(
            status_code=422,
            detail="Calculated shares do not match the expense amount"
        )

    return split_repository.replace_expense_splits(
        db,
        expense,
        split_data,
        request.split_type
    )


def get_splits_for_expense(
    db: Session,
    expense_id: int,
    current_user
):
    expense = expense_repository.get_expense_by_id(
        db, expense_id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    membership = group_repository.get_membership(
        db, expense.group_id, current_user.id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    return split_repository.get_expense_splits(
        db, expense_id
    )
