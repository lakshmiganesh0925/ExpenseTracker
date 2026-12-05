
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.repositories import group_repository as repo


def create_new_group(db: Session, name: str, user_id: int):
    try:
        return repo.create_group(db, name, user_id)
    except Exception:
        db.rollback()
        raise


def list_user_groups(db: Session, user_id: int):
    return repo.get_user_groups(db, user_id)


def get_group_details(db: Session, group_id: int, user_id: int):
    group = repo.get_group_by_id(db, group_id)

    if not group:
        raise HTTPException(
            status_code=404,
            detail="Group not found"
        )

    membership = repo.get_membership(
        db, group_id, user_id
    )

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this group"
        )

    group.members = repo.get_group_members(db, group_id)

    return group


def add_member(
    db: Session,
    group_id: int,
    email: str,
    current_user_id: int
):
    group = repo.get_group_by_id(db, group_id)

    if not group:
        raise HTTPException(
            status_code=404,
            detail="Group not found"
        )

    admin = repo.get_membership(
        db, group_id, current_user_id
    )

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only group admins can add members"
        )

    user = repo.get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User with this email does not exist"
        )

    existing = repo.get_membership(
        db, group_id, user.id
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="User is already a member"
        )

    try:
        return repo.add_group_member(
            db,
            group_id,
            user.id,
            "member"
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="User is already a member"
        )


def remove_member(
    db: Session,
    group_id: int,
    target_user_id: int,
    current_user_id: int
):
    group = repo.get_group_by_id(db, group_id)

    if not group:
        raise HTTPException(
            status_code=404,
            detail="Group not found"
        )

    admin = repo.get_membership(
        db, group_id, current_user_id
    )

    if not admin or admin.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only group admins can remove members"
        )

    target = repo.get_membership(
        db, group_id, target_user_id
    )

    if not target:
        raise HTTPException(
            status_code=404,
            detail="Group member not found"
        )

    if target_user_id == group.created_by:
        raise HTTPException(
            status_code=400,
            detail="The group creator cannot be removed"
        )

    repo.remove_group_member(db, target)

    return {"message": "Member removed successfully"}


def change_member_role(
    db: Session,
    group_id: int,
    target_user_id: int,
    role: str,
    current_user_id: int
):
    group = repo.get_group_by_id(db, group_id)

    if not group:
        raise HTTPException(404, "Group not found")

    admin = repo.get_membership(
        db, group_id, current_user_id
    )

    if not admin or admin.role != "admin":
        raise HTTPException(
            403,
            "Only group admins can change roles"
        )

    target = repo.get_membership(
        db, group_id, target_user_id
    )

    if not target:
        raise HTTPException(404, "Group member not found")

    if target_user_id == group.created_by and role != "admin":
        raise HTTPException(
            400,
            "The group creator must remain an admin"
        )

    try:
        return repo.update_member_role(db, target, role)
    except Exception:
        db.rollback()
        raise
