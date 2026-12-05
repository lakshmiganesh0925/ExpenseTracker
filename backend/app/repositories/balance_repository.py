
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.split import Split
from app.models.settlement import Settlement


def get_group_expenses(db: Session, group_id: int):
    return (
        db.query(Expense)
        .filter(Expense.group_id == group_id)
        .all()
    )


def get_expense_splits(db: Session, expense_id: int):
    return (
        db.query(Split)
        .filter(Split.expense_id == expense_id)
        .all()
    )


def get_group_settlements(db: Session, group_id: int):
    return (
        db.query(Settlement)
        .filter(Settlement.group_id == group_id)
        .all()
    )
