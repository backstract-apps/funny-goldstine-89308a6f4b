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


async def get_meal_entries_id(db: Session, id: int):

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))

    meal_entries_one = query.first()

    meal_entries_one = (
        (
            meal_entries_one.to_dict()
            if hasattr(meal_entries_one, "to_dict")
            else vars(meal_entries_one)
        )
        if meal_entries_one
        else meal_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_one": meal_entries_one},
    }
    return res


async def post_meal_entries(db: Session, raw_data: schemas.PostMealEntries):
    user_id: int = raw_data.user_id
    daily_log_id: int = raw_data.daily_log_id
    meal_type: str = raw_data.meal_type
    description: str = raw_data.description
    logged_at: str = convert_to_datetime(raw_data.logged_at)

    record_to_be_added = {
        "user_id": user_id,
        "logged_at": logged_at,
        "meal_type": meal_type,
        "description": description,
        "daily_log_id": daily_log_id,
    }
    new_meal_entries = models.MealEntries(**record_to_be_added)
    db.add(new_meal_entries)
    db.commit()
    db.refresh(new_meal_entries)
    meal_entries_inserted_record = new_meal_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_inserted_record": meal_entries_inserted_record},
    }
    return res


async def put_meal_entries_id(db: Session, raw_data: schemas.PutMealEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    daily_log_id: int = raw_data.daily_log_id
    meal_type: str = raw_data.meal_type
    description: str = raw_data.description
    logged_at: str = convert_to_datetime(raw_data.logged_at)

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))
    meal_entries_edited_record = query.first()

    if meal_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "logged_at": logged_at,
            "meal_type": meal_type,
            "description": description,
            "daily_log_id": daily_log_id,
        }.items():
            setattr(meal_entries_edited_record, key, value)

        db.commit()
        db.refresh(meal_entries_edited_record)

        meal_entries_edited_record = (
            meal_entries_edited_record.to_dict()
            if hasattr(meal_entries_edited_record, "to_dict")
            else vars(meal_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_edited_record": meal_entries_edited_record},
    }
    return res


async def delete_meal_entries_id(db: Session, id: int):

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_entries_deleted = record_to_delete.to_dict()
    else:
        meal_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_deleted": meal_entries_deleted},
    }
    return res


async def get_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    goals_one = query.first()

    goals_one = (
        (goals_one.to_dict() if hasattr(goals_one, "to_dict") else vars(goals_one))
        if goals_one
        else goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_one": goals_one},
    }
    return res


async def post_goals(db: Session, raw_data: schemas.PostGoals):
    user_id: int = raw_data.user_id
    metric_type: str = raw_data.metric_type
    target_value: float = raw_data.target_value
    frequency: str = raw_data.frequency
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "frequency": frequency,
        "is_active": is_active,
        "created_at": created_at,
        "metric_type": metric_type,
        "target_value": target_value,
    }
    new_goals = models.Goals(**record_to_be_added)
    db.add(new_goals)
    db.commit()
    db.refresh(new_goals)
    goals_inserted_record = new_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_inserted_record": goals_inserted_record},
    }
    return res


async def put_goals_id(db: Session, raw_data: schemas.PutGoalsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    metric_type: str = raw_data.metric_type
    target_value: float = raw_data.target_value
    frequency: str = raw_data.frequency
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))
    goals_edited_record = query.first()

    if goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "frequency": frequency,
            "is_active": is_active,
            "created_at": created_at,
            "metric_type": metric_type,
            "target_value": target_value,
        }.items():
            setattr(goals_edited_record, key, value)

        db.commit()
        db.refresh(goals_edited_record)

        goals_edited_record = (
            goals_edited_record.to_dict()
            if hasattr(goals_edited_record, "to_dict")
            else vars(goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_edited_record": goals_edited_record},
    }
    return res


async def delete_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        goals_deleted = record_to_delete.to_dict()
    else:
        goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_deleted": goals_deleted},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    unit_preference: str = raw_data.unit_preference
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "unit_preference": unit_preference,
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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    unit_preference: str = raw_data.unit_preference
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "unit_preference": unit_preference,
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


async def post_notification_settings(
    db: Session, raw_data: schemas.PostNotificationSettings
):
    user_id: int = raw_data.user_id
    type: str = raw_data.type
    is_enabled: int = raw_data.is_enabled
    time_of_day: str = raw_data.time_of_day
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "user_id": user_id,
        "created_at": created_at,
        "is_enabled": is_enabled,
        "time_of_day": time_of_day,
    }
    new_notification_settings = models.NotificationSettings(**record_to_be_added)
    db.add(new_notification_settings)
    db.commit()
    db.refresh(new_notification_settings)
    notification_settings_inserted_record = new_notification_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_settings_inserted_record": notification_settings_inserted_record
        },
    }
    return res


async def put_notification_settings_id(
    db: Session, raw_data: schemas.PutNotificationSettingsId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    type: str = raw_data.type
    is_enabled: int = raw_data.is_enabled
    time_of_day: str = raw_data.time_of_day
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.NotificationSettings)
    query = query.filter(and_(models.NotificationSettings.id == id))
    notification_settings_edited_record = query.first()

    if notification_settings_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "user_id": user_id,
            "created_at": created_at,
            "is_enabled": is_enabled,
            "time_of_day": time_of_day,
        }.items():
            setattr(notification_settings_edited_record, key, value)

        db.commit()
        db.refresh(notification_settings_edited_record)

        notification_settings_edited_record = (
            notification_settings_edited_record.to_dict()
            if hasattr(notification_settings_edited_record, "to_dict")
            else vars(notification_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_settings_edited_record": notification_settings_edited_record
        },
    }
    return res


async def delete_notification_settings_id(db: Session, id: int):

    query = db.query(models.NotificationSettings)
    query = query.filter(and_(models.NotificationSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notification_settings_deleted = record_to_delete.to_dict()
    else:
        notification_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_settings_deleted": notification_settings_deleted},
    }
    return res


async def get_daily_logs_id(db: Session, id: int):

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))

    daily_logs_one = query.first()

    daily_logs_one = (
        (
            daily_logs_one.to_dict()
            if hasattr(daily_logs_one, "to_dict")
            else vars(daily_logs_one)
        )
        if daily_logs_one
        else daily_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_one": daily_logs_one},
    }
    return res


async def post_daily_logs(db: Session, raw_data: schemas.PostDailyLogs):
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    steps: int = raw_data.steps
    water_intake_ml: int = raw_data.water_intake_ml
    sleep_hours: float = raw_data.sleep_hours
    weight_kg: float = raw_data.weight_kg
    last_logged_at: str = convert_to_datetime(raw_data.last_logged_at)

    record_to_be_added = {
        "steps": steps,
        "user_id": user_id,
        "log_date": log_date,
        "weight_kg": weight_kg,
        "sleep_hours": sleep_hours,
        "last_logged_at": last_logged_at,
        "water_intake_ml": water_intake_ml,
    }
    new_daily_logs = models.DailyLogs(**record_to_be_added)
    db.add(new_daily_logs)
    db.commit()
    db.refresh(new_daily_logs)
    daily_logs_inserted_record = new_daily_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_inserted_record": daily_logs_inserted_record},
    }
    return res


async def put_daily_logs_id(db: Session, raw_data: schemas.PutDailyLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    steps: int = raw_data.steps
    water_intake_ml: int = raw_data.water_intake_ml
    sleep_hours: float = raw_data.sleep_hours
    weight_kg: float = raw_data.weight_kg
    last_logged_at: str = convert_to_datetime(raw_data.last_logged_at)

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))
    daily_logs_edited_record = query.first()

    if daily_logs_edited_record:
        for key, value in {
            "id": id,
            "steps": steps,
            "user_id": user_id,
            "log_date": log_date,
            "weight_kg": weight_kg,
            "sleep_hours": sleep_hours,
            "last_logged_at": last_logged_at,
            "water_intake_ml": water_intake_ml,
        }.items():
            setattr(daily_logs_edited_record, key, value)

        db.commit()
        db.refresh(daily_logs_edited_record)

        daily_logs_edited_record = (
            daily_logs_edited_record.to_dict()
            if hasattr(daily_logs_edited_record, "to_dict")
            else vars(daily_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_edited_record": daily_logs_edited_record},
    }
    return res


async def get_meal_entries(db: Session):

    query = db.query(models.MealEntries)

    meal_entries_all = query.all()
    meal_entries_all = (
        [new_data.to_dict() for new_data in meal_entries_all]
        if meal_entries_all
        else meal_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_all": meal_entries_all},
    }
    return res


async def delete_daily_logs_id(db: Session, id: int):

    query = db.query(models.DailyLogs)
    query = query.filter(and_(models.DailyLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_logs_deleted = record_to_delete.to_dict()
    else:
        daily_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_deleted": daily_logs_deleted},
    }
    return res


async def get_goals(db: Session):

    query = db.query(models.Goals)

    goals_all = query.all()
    goals_all = (
        [new_data.to_dict() for new_data in goals_all] if goals_all else goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_all": goals_all},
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


async def get_notification_settings_id(db: Session, id: int):

    query = db.query(models.NotificationSettings)
    query = query.filter(and_(models.NotificationSettings.id == id))

    notification_settings_one = query.first()

    notification_settings_one = (
        (
            notification_settings_one.to_dict()
            if hasattr(notification_settings_one, "to_dict")
            else vars(notification_settings_one)
        )
        if notification_settings_one
        else notification_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_settings_one": notification_settings_one},
    }
    return res


async def get_notification_settings(db: Session):

    query = db.query(models.NotificationSettings)

    notification_settings_all = query.all()
    notification_settings_all = (
        [new_data.to_dict() for new_data in notification_settings_all]
        if notification_settings_all
        else notification_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_settings_all": notification_settings_all},
    }
    return res


async def get_daily_logs(db: Session):

    query = db.query(models.DailyLogs)

    daily_logs_all = query.all()
    daily_logs_all = (
        [new_data.to_dict() for new_data in daily_logs_all]
        if daily_logs_all
        else daily_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_logs_all": daily_logs_all},
    }
    return res
