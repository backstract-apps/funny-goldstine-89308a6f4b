from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    unit_preference = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Goals(Base):
    __tablename__ = 'goals'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    metric_type = Column(String, primary_key=False )
    target_value = Column(Float, primary_key=False )
    frequency = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class DailyLogs(Base):
    __tablename__ = 'daily_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    log_date = Column(Date, primary_key=False )
    steps = Column(Integer, primary_key=False )
    water_intake_ml = Column(Integer, primary_key=False )
    sleep_hours = Column(Float, primary_key=False )
    weight_kg = Column(Float, primary_key=False )
    last_logged_at = Column(DateTime, primary_key=False )


class MealEntries(Base):
    __tablename__ = 'meal_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    daily_log_id = Column(Integer, primary_key=False )
    meal_type = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    logged_at = Column(DateTime, primary_key=False )


class NotificationSettings(Base):
    __tablename__ = 'notification_settings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    is_enabled = Column(Integer, primary_key=False )
    time_of_day = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


