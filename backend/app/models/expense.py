
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)

    group_id = Column(
        Integer,
        ForeignKey("groups.id"),
        nullable=False
    )

    paid_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    description = Column(String(255), nullable=False)

    total_amount_paise = Column(Integer, nullable=False)

    split_type = Column(String(20), nullable=False, default="equal")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "total_amount_paise > 0",
            name="check_expense_amount_positive"
        ),
    )

    group = relationship("Group", back_populates="expenses")

    payer = relationship(
        "User",
        back_populates="expenses_paid",
        foreign_keys=[paid_by]
    )

    splits = relationship(
        "Split",
        back_populates="expense",
        cascade="all, delete-orphan"
    )
