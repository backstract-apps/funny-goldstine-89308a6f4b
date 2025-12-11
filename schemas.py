from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    unit_preference: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    unit_preference: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[float]=None
    frequency: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[float]=None
    frequency: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    steps: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[float]=None
    weight_kg: Optional[float]=None
    last_logged_at: Optional[Any]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    steps: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[float]=None
    weight_kg: Optional[float]=None
    last_logged_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealEntries(BaseModel):
    user_id: Optional[int]=None
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[Any]=None


class ReadMealEntries(BaseModel):
    user_id: Optional[int]=None
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[Any]=None
    class Config:
        from_attributes = True


class NotificationSettings(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    is_enabled: Optional[int]=None
    time_of_day: Optional[str]=None
    created_at: Optional[Any]=None


class ReadNotificationSettings(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    is_enabled: Optional[int]=None
    time_of_day: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMealEntries(BaseModel):
    user_id: Optional[int]=None
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    daily_log_id: Optional[int]=None
    meal_type: Optional[str]=None
    description: Optional[str]=None
    logged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGoals(BaseModel):
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[Any]=None
    frequency: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    metric_type: Optional[str]=None
    target_value: Optional[Any]=None
    frequency: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    unit_preference: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    unit_preference: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotificationSettings(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    is_enabled: Optional[int]=None
    time_of_day: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationSettingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    type: Optional[str]=None
    is_enabled: Optional[int]=None
    time_of_day: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    steps: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[Any]=None
    weight_kg: Optional[Any]=None
    last_logged_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    steps: Optional[int]=None
    water_intake_ml: Optional[int]=None
    sleep_hours: Optional[Any]=None
    weight_kg: Optional[Any]=None
    last_logged_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notification_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_notification_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
