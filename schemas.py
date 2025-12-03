from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_datetime: Optional[Any]=None
    is_completed: Optional[int]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_datetime: Optional[Any]=None
    is_completed: Optional[int]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ProjectMembers(BaseModel):
    project_id: int
    user_id: int
    permission_level: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProjectMembers(BaseModel):
    project_id: int
    user_id: int
    permission_level: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    project_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_datetime: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    parent_task_id: Optional[int]=None
    title: Optional[str]=None
    priority: Optional[int]=None
    due_datetime: Optional[str]=None
    is_completed: Optional[int]=None
    recurrence_rule: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectMembersProjectId(BaseModel):
    project_id: int = Field(...)
    user_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjectMembers(BaseModel):
    project_id: int = Field(...)
    user_id: int = Field(...)
    permission_level: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: int = Field(...)
    tag_id: int = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    settings_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectMembersProjectIdQueryParams(BaseModel):
    """Query parameter validation for get_project_members_project_id"""
    project_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectMembersProjectIdQueryParams(BaseModel):
    """Query parameter validation for delete_project_members_project_id"""
    project_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
