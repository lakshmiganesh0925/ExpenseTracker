
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import (
    group_repository,
    settlement_repository
)
from app.services import balance_service


def record_settlement(
    db: Session,
    group_id: int,
    current_user,
    data
):
    # Verify that the logged-in user belongs to the group.
    group_repository_membership = group_repository.get_membership(
        db, group_id, current_user.id
    )

    if not group_repository_membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    # Only the logged-in payer can record this payment.
    if data.paid_by != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only record a payment made by yourself"
        )

    if data.paid_by == data.received_by:
        raise HTTPException(
            status_code=422,
            detail="Payer and receiver cannot be the same user"
        )

    receiver_membership = group_repository.get_membership(
        db, group_id, data.received_by
    )

    if not receiver_membership:
        raise HTTPException(
            status_code=422,
            detail="Receiver is not a member of this group"
        )

    # Calculate outstanding balances before recording payment.
    balances = balance_service.calculate_group_balances(
        db, group_id, current_user
    )

    suggested = balance_service.generate_suggested_payments(
        balances
    )

    allowed_amount = next(
        (
            item["amount_paise"]
            for item in suggested
            if (
                item["paid_by"] == data.paid_by
                and item["received_by"] == data.received_by
            )
        ),
        0
    )

    if allowed_amount == 0:
        raise HTTPException(
            status_code=422,
            detail="There is no outstanding suggested payment between these members"
        )

    if data.amount_paise > allowed_amount:
        raise HTTPException(
            status_code=422,
            detail=f"Payment exceeds the current suggested amount of {allowed_amount} paise"
        )

    settlement_data = {
        "group_id": group_id,
        "paid_by": data.paid_by,
        "received_by": data.received_by,
        "amount_paise": data.amount_paise
    }

    return settlement_repository.create_settlement(
        db, settlement_data
    )


def get_settlement_history(
    db: Session,
    group_id: int,
    current_user
):
    membership = group_repository.get_membership(
        db, group_id, current_user.id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    return settlement_repository.get_group_settlements(
        db, group_id
    )
