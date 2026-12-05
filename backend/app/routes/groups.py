
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User

from app.routes.auth import get_current_user

from app.schemas.group import GroupMemberRoleUpdate
from app.schemas.group import (
    GroupCreate,
    GroupResponse,
    GroupMemberAdd,
    GroupMemberResponse,
    GroupDetailResponse
)

from app.services import group_service


router = APIRouter(
    prefix="/groups",
    tags=["Groups"]
)


@router.post(
    "",
    response_model=GroupResponse,
    status_code=status.HTTP_201_CREATED
)
def create_group(
    group_data: GroupCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return group_service.create_new_group(
        db,
        group_data.name,
        current_user.id
    )


@router.get(
    "",
    response_model=list[GroupResponse]
)
def get_my_groups(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return group_service.list_user_groups(
        db,
        current_user.id
    )


@router.get(
    "/{group_id}",
    response_model=GroupDetailResponse
)
def get_group(
    group_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return group_service.get_group_details(
        db,
        group_id,
        current_user.id
    )


@router.post(
    "/{group_id}/members",
    response_model=GroupMemberResponse,
    status_code=status.HTTP_201_CREATED
)
def add_member(
    group_id: int,
    member_data: GroupMemberAdd,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return group_service.add_member(
        db,
        group_id,
        member_data.email,
        current_user.id
    )


@router.delete(
    "/{group_id}/members/{user_id}"
)
def remove_member(
    group_id: int,
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return group_service.remove_member(
        db,
        group_id,
        user_id,
        current_user.id
    )


@router.patch(
    "/{group_id}/members/{user_id}/role",
    response_model=GroupMemberResponse
)
def update_member_role(
    group_id: int,
    user_id: int,
    role_data: GroupMemberRoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return group_service.change_member_role(
        db,
        group_id,
        user_id,
        role_data.role,
        current_user.id
    )
