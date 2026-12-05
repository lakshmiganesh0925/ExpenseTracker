
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories import expense_repository
from app.repositories import group_repository


def check_group_membership(db: Session, group_id: int, user_id: int):
    membership = group_repository.get_membership(
        db, group_id, user_id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    return membership


def check_expense_permission(
    db: Session,
    expense,
    current_user: User
):
    membership = check_group_membership(
        db,
        expense.group_id,
        current_user.id
    )

    is_admin = membership.role == "admin"
    is_payer = expense.paid_by == current_user.id

    if not (is_admin or is_payer):
        raise HTTPException(
            status_code=403,
            detail="Only the payer or group admin can modify this expense"
        )


def create_new_expense(
    db: Session,
    group_id: int,
    current_user: User,
    data
):
    check_group_membership(db, group_id, current_user.id)

    payer_membership = check_group_membership(
        db,
        group_id,
        data.paid_by
    )

    expense_data = {
        "group_id": group_id,
        "paid_by": data.paid_by,
        "description": data.description,
        "total_amount_paise": data.total_amount_paise,
        "split_type": data.split_type,
    }

    try:
        return expense_repository.create_expense(
            db, expense_data
        )
    except Exception:
        db.rollback()
        raise


def list_group_expenses(
    db: Session,
    group_id: int,
    current_user: User
):
    check_group_membership(db, group_id, current_user.id)

    return expense_repository.get_group_expenses(
        db, group_id
    )


def get_expense(
    db: Session,
    expense_id: int,
    current_user: User
):
    expense = expense_repository.get_expense_by_id(
        db, expense_id
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    check_group_membership(
        db, expense.group_id, current_user.id
    )

    return expense


def update_existing_expense(
    db: Session,
    expense_id: int,
    current_user: User,
    data
):
    expense = get_expense(db, expense_id, current_user)

    check_expense_permission(db, expense, current_user)

    update_data = data.model_dump(exclude_unset=True)

    if "paid_by" in update_data and update_data["paid_by"] is not None:
        check_group_membership(
            db,
            expense.group_id,
            update_data["paid_by"]
        )

    try:
        return expense_repository.update_expense(
            db, expense, update_data
        )
    except Exception:
        db.rollback()
        raise


def delete_existing_expense(
    db: Session,
    expense_id: int,
    current_user: User
):
    expense = get_expense(db, expense_id, current_user)

    check_expense_permission(db, expense, current_user)

    try:
        expense_repository.delete_expense(db, expense)
    except Exception:
        db.rollback()
        raise

    return {"message": "Expense deleted successfully"}
