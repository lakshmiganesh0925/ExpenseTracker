
from sqlalchemy.orm import Session

from app.models.group import Group
from app.models.group_member import GroupMember
from app.models.user import User


def create_group(db: Session, name: str, user_id: int):
    group = Group(
        name=name,
        created_by=user_id
    )

    db.add(group)
    db.flush()

    membership = GroupMember(
        group_id=group.id,
        user_id=user_id,
        role="admin"
    )

    db.add(membership)
    db.commit()
    db.refresh(group)

    return group


def get_user_groups(db: Session, user_id: int):
    return (
        db.query(Group)
        .join(GroupMember, Group.id == GroupMember.group_id)
        .filter(GroupMember.user_id == user_id)
        .order_by(Group.created_at.desc())
        .all()
    )


def get_group_by_id(db: Session, group_id: int):
    return db.query(Group).filter(
        Group.id == group_id
    ).first()


def get_membership(
    db: Session,
    group_id: int,
    user_id: int
):
    return db.query(GroupMember).filter(
        GroupMember.group_id == group_id,
        GroupMember.user_id == user_id
    ).first()


def get_group_members(db: Session, group_id: int):
    return (
        db.query(GroupMember)
        .filter(GroupMember.group_id == group_id)
        .order_by(GroupMember.joined_at.asc())
        .all()
    )


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(
        User.email == email
    ).first()


def add_group_member(
    db: Session,
    group_id: int,
    user_id: int,
    role: str = "member"
):
    member = GroupMember(
        group_id=group_id,
        user_id=user_id,
        role=role
    )

    db.add(member)
    db.commit()
    db.refresh(member)

    return member


def remove_group_member(db: Session, membership: GroupMember):
    db.delete(membership)
    db.commit()


def update_member_role(
    db: Session,
    membership: GroupMember,
    role: str
):
    membership.role = role
    db.commit()
    db.refresh(membership)
    return membership
