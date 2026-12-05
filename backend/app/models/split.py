
from sqlalchemy import (
    Column, Integer, ForeignKey,
    UniqueConstraint, CheckConstraint
)
from sqlalchemy.orm import relationship

from app.database import Base


class Split(Base):
    __tablename__ = "splits"

    __table_args__ = (
        UniqueConstraint(
            "expense_id",
            "user_id",
            name="uq_expense_user_split"
        ),
        CheckConstraint(
            "amount_paise >= 0",
            name="ck_split_nonnegative"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    expense_id = Column(
        Integer,
        ForeignKey("expenses.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    amount_paise = Column(Integer, nullable=False)

    expense = relationship("Expense", back_populates="splits")
    user = relationship("User", back_populates="splits")
