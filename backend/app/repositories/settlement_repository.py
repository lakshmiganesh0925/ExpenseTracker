
from sqlalchemy.orm import Session

from app.models.settlement import Settlement


def create_settlement(db: Session, settlement_data: dict):
    settlement = Settlement(**settlement_data)

    try:
        db.add(settlement)
        db.commit()
        db.refresh(settlement)
        return settlement
    except Exception:
        db.rollback()
        raise


def get_group_settlements(db: Session, group_id: int):
    return (
        db.query(Settlement)
        .filter(Settlement.group_id == group_id)
        .order_by(Settlement.created_at.desc())
        .all()
    )
