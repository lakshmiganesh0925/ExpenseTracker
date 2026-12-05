
from sqlalchemy.orm import Session

from app.models.split import Split
from app.models.expense import Expense


def replace_expense_splits(
    db: Session,
    expense: Expense,
    split_data: list[dict],
    split_type: str
):
    try:
        db.query(Split).filter(
            Split.expense_id == expense.id
        ).delete(synchronize_session=False)

        new_splits = [
            Split(
                expense_id=expense.id,
                user_id=item["user_id"],
                amount_paise=item["amount_paise"]
            )
            for item in split_data
        ]

        db.add_all(new_splits)
        expense.split_type = split_type

        db.commit()

        return (
            db.query(Split)
            .filter(Split.expense_id == expense.id)
            .order_by(Split.user_id)
            .all()
        )

    except Exception:
        db.rollback()
        raise


def get_expense_splits(db: Session, expense_id: int):
    return (
        db.query(Split)
        .filter(Split.expense_id == expense_id)
        .order_by(Split.user_id)
        .all()
    )
