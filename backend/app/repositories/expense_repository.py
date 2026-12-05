
from sqlalchemy.orm import Session

from app.models.expense import Expense


def create_expense(db: Session, expense_data: dict):
    expense = Expense(**expense_data)

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense


def get_expense_by_id(db: Session, expense_id: int):
    return (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )


def get_group_expenses(db: Session, group_id: int):
    return (
        db.query(Expense)
        .filter(Expense.group_id == group_id)
        .order_by(Expense.created_at.desc())
        .all()
    )


def update_expense(db: Session, expense, update_data: dict):
    for key, value in update_data.items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)

    return expense


def delete_expense(db: Session, expense):
    db.delete(expense)
    db.commit()
