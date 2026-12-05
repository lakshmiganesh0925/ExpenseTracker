
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from datetime import datetime


class GroupCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class GroupResponse(BaseModel):
    id: int
    name: str
    created_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class GroupMemberAdd(BaseModel):
    email: EmailStr


class GroupMemberResponse(BaseModel):
    id: int
    group_id: int
    user_id: int
    role: str
    joined_at: datetime

    model_config = ConfigDict(from_attributes=True)


class GroupDetailResponse(GroupResponse):
    members: list[GroupMemberResponse] = []


class GroupMemberRoleUpdate(BaseModel):
    role: str = Field(pattern="^(admin|member)$")
