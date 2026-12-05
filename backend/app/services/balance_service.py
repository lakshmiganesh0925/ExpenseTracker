
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import (
    balance_repository,
    group_repository
)


def calculate_group_balances(
    db: Session,
    group_id: int,
    current_user
):
    # Only group members can see balances.
    membership = group_repository.get_membership(
        db, group_id, current_user.id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    members = group_repository.get_group_members(
        db, group_id
    )

    # Initialize balances for all group members.
    balances = {}

    for member in members:
        balances[member.user_id] = {
            "user_id": member.user_id,
            "total_paid_paise": 0,
            "total_owed_paise": 0,
            "net_balance_paise": 0
        }

    expenses = balance_repository.get_group_expenses(
        db, group_id
    )

    for expense in expenses:
        if expense.paid_by not in balances:
            raise HTTPException(
                status_code=409,
                detail="Expense payer is no longer a group member"
            )

        # Add the amount paid by the payer.
        balances[expense.paid_by]["total_paid_paise"] += (
            expense.total_amount_paise
        )

        splits = balance_repository.get_expense_splits(
            db, expense.id
        )

        # Do not calculate balances for an expense
        # until its shares have been created.
        if not splits:
            raise HTTPException(
                status_code=409,
                detail=f"Expense {expense.id} has no splits yet"
            )

        split_total = 0

        for split in splits:
            if split.user_id not in balances:
                raise HTTPException(
                    status_code=409,
                    detail="An expense participant is no longer a group member"
                )

            balances[split.user_id]["total_owed_paise"] += (
                split.amount_paise
            )

            split_total += split.amount_paise

        if split_total != expense.total_amount_paise:
            raise HTTPException(
                status_code=409,
                detail=f"Expense {expense.id} has invalid split totals"
            )

    settlements = balance_repository.get_group_settlements(
        db, group_id
    )

    for settlement in settlements:
        if (
            settlement.paid_by not in balances
            or settlement.received_by not in balances
        ):
            raise HTTPException(
                status_code=409,
                detail="A settlement references a non-member"
            )

        balances[settlement.paid_by]["net_balance_paise"] -= (
            settlement.amount_paise
        )

        balances[settlement.received_by]["net_balance_paise"] += (
            settlement.amount_paise
        )

    # Calculate each member's net balance.
    for user_id, item in balances.items():
        item["net_balance_paise"] += (
            item["total_paid_paise"]
            - item["total_owed_paise"]
        )

    # A valid group should always have a total net balance of zero.
    total_net = sum(
        item["net_balance_paise"]
        for item in balances.values()
    )

    if total_net != 0:
        raise HTTPException(
            status_code=409,
            detail="Group balances are inconsistent"
        )

    return sorted(
        balances.values(),
        key=lambda item: item["user_id"]
    )


def generate_suggested_payments(balances: list[dict]):
    creditors = []
    debtors = []

    for item in balances:
        amount = item["net_balance_paise"]

        if amount > 0:
            creditors.append({
                "user_id": item["user_id"],
                "amount": amount
            })

        elif amount < 0:
            debtors.append({
                "user_id": item["user_id"],
                "amount": -amount
            })

    creditors.sort(key=lambda x: x["user_id"])
    debtors.sort(key=lambda x: x["user_id"])

    payments = []

    creditor_index = 0
    debtor_index = 0

    while (
        creditor_index < len(creditors)
        and debtor_index < len(debtors)
    ):
        creditor = creditors[creditor_index]
        debtor = debtors[debtor_index]

        payment_amount = min(
            creditor["amount"],
            debtor["amount"]
        )

        payments.append({
            "paid_by": debtor["user_id"],
            "received_by": creditor["user_id"],
            "amount_paise": payment_amount
        })

        creditor["amount"] -= payment_amount
        debtor["amount"] -= payment_amount

        if creditor["amount"] == 0:
            creditor_index += 1

        if debtor["amount"] == 0:
            debtor_index += 1

    return payments
