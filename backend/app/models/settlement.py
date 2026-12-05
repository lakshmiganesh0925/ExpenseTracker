
from sqlalchemy import (
    Column, Integer, ForeignKey,
    DateTime, CheckConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Settlement(Base):
    __tablename__ = "settlements"

    __table_args__ = (
        CheckConstraint(
            "amount_paise > 0",
            name="ck_settlement_positive_amount"
        ),
        CheckConstraint(
            "paid_by != received_by",
            name="ck_settlement_different_users"
        ),
    )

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

    received_by = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    amount_paise = Column(Integer, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    group = relationship("Group", back_populates="settlements")

    payer = relationship(
        "User",
        foreign_keys=[paid_by]
    )

    receiver = relationship(
        "User",
        foreign_keys=[received_by]
    )
