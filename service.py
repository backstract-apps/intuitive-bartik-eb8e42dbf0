from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_project_members_project_id(db: Session, project_id: int):

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.project_id == project_id))

    project_members_one = query.first()

    project_members_one = (
        (
            project_members_one.to_dict()
            if hasattr(project_members_one, "to_dict")
            else vars(project_members_one)
        )
        if project_members_one
        else project_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_one": project_members_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    assignee_id: int = raw_data.assignee_id
    creator_id: int = raw_data.creator_id
    parent_task_id: int = raw_data.parent_task_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    due_datetime: str = raw_data.due_datetime
    is_completed: int = raw_data.is_completed
    recurrence_rule: str = raw_data.recurrence_rule
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "priority": priority,
        "created_at": created_at,
        "creator_id": creator_id,
        "project_id": project_id,
        "assignee_id": assignee_id,
        "due_datetime": due_datetime,
        "is_completed": is_completed,
        "parent_task_id": parent_task_id,
        "recurrence_rule": recurrence_rule,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    assignee_id: int = raw_data.assignee_id
    creator_id: int = raw_data.creator_id
    parent_task_id: int = raw_data.parent_task_id
    title: str = raw_data.title
    priority: int = raw_data.priority
    due_datetime: str = raw_data.due_datetime
    is_completed: int = raw_data.is_completed
    recurrence_rule: str = raw_data.recurrence_rule
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "priority": priority,
            "created_at": created_at,
            "creator_id": creator_id,
            "project_id": project_id,
            "assignee_id": assignee_id,
            "due_datetime": due_datetime,
            "is_completed": is_completed,
            "parent_task_id": parent_task_id,
            "recurrence_rule": recurrence_rule,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def put_project_members_project_id(
    db: Session, raw_data: schemas.PutProjectMembersProjectId
):
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    permission_level: str = raw_data.permission_level
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.project_id == project_id))
    project_members_edited_record = query.first()

    if project_members_edited_record:
        for key, value in {
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
            "permission_level": permission_level,
        }.items():
            setattr(project_members_edited_record, key, value)

        db.commit()
        db.refresh(project_members_edited_record)

        project_members_edited_record = (
            project_members_edited_record.to_dict()
            if hasattr(project_members_edited_record, "to_dict")
            else vars(project_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_edited_record": project_members_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    settings_json: str = raw_data.settings_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "settings_json": settings_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    color_code: str = raw_data.color_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "color_code": color_code,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    owner_id: int = raw_data.owner_id
    title: str = raw_data.title
    description: str = raw_data.description
    color_code: str = raw_data.color_code
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "owner_id": owner_id,
        "color_code": color_code,
        "created_at": created_at,
        "description": description,
        "is_archived": is_archived,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def get_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(db: Session, raw_data: schemas.PostNotifications):
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "is_read": is_read,
        "message": message,
        "task_id": task_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    color_code: str = raw_data.color_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "owner_id": owner_id,
        "color_code": color_code,
        "created_at": created_at,
    }
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def post_task_tags(db: Session, raw_data: schemas.PostTaskTags):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "tag_id": tag_id,
        "task_id": task_id,
        "created_at": created_at,
    }
    new_task_tags = models.TaskTags(**record_to_be_added)
    db.add(new_task_tags)
    db.commit()
    db.refresh(new_task_tags)
    task_tags_inserted_record = new_task_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_inserted_record": task_tags_inserted_record},
    }
    return res


async def get_notifications(db: Session):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def get_project_members(db: Session):

    query = db.query(models.ProjectMembers)

    project_members_all = query.all()
    project_members_all = (
        [new_data.to_dict() for new_data in project_members_all]
        if project_members_all
        else project_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_all": project_members_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    task_tags_one = query.first()

    task_tags_one = (
        (
            task_tags_one.to_dict()
            if hasattr(task_tags_one, "to_dict")
            else vars(task_tags_one)
        )
        if task_tags_one
        else task_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_one": task_tags_one},
    }
    return res


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def get_task_tags(db: Session):

    query = db.query(models.TaskTags)

    task_tags_all = query.all()
    task_tags_all = (
        [new_data.to_dict() for new_data in task_tags_all]
        if task_tags_all
        else task_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_all": task_tags_all},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def delete_project_members_project_id(db: Session, project_id: int):

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.project_id == project_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        project_members_deleted = record_to_delete.to_dict()
    else:
        project_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_deleted": project_members_deleted},
    }
    return res


async def post_project_members(db: Session, raw_data: schemas.PostProjectMembers):
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    permission_level: str = raw_data.permission_level
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
        "permission_level": permission_level,
    }
    new_project_members = models.ProjectMembers(**record_to_be_added)
    db.add(new_project_members)
    db.commit()
    db.refresh(new_project_members)
    project_members_inserted_record = new_project_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_inserted_record": project_members_inserted_record},
    }
    return res


async def put_notifications_id(db: Session, raw_data: schemas.PutNotificationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    task_id: int = raw_data.task_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "is_read": is_read,
            "message": message,
            "task_id": task_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()
        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def put_task_tags_task_id(db: Session, raw_data: schemas.PutTaskTagsTaskId):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))
    task_tags_edited_record = query.first()

    if task_tags_edited_record:
        for key, value in {
            "tag_id": tag_id,
            "task_id": task_id,
            "created_at": created_at,
        }.items():
            setattr(task_tags_edited_record, key, value)

        db.commit()
        db.refresh(task_tags_edited_record)

        task_tags_edited_record = (
            task_tags_edited_record.to_dict()
            if hasattr(task_tags_edited_record, "to_dict")
            else vars(task_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_edited_record": task_tags_edited_record},
    }
    return res


async def delete_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res


async def delete_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_tags_deleted = record_to_delete.to_dict()
    else:
        task_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_deleted": task_tags_deleted},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    title: str = raw_data.title
    description: str = raw_data.description
    color_code: str = raw_data.color_code
    is_archived: int = raw_data.is_archived
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "owner_id": owner_id,
            "color_code": color_code,
            "created_at": created_at,
            "description": description,
            "is_archived": is_archived,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    settings_json: str = raw_data.settings_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "settings_json": settings_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
