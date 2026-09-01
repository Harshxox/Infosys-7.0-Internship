"""
 * Project Name : Billing Platform
 * File Name    : init_db.py
 * Authors      : Harshdeep Sharma, Anush Jowin A
 * Date         : 28 August 2026
 * Description  : Configures database connections, session management, and schema initialization.
"""

from app.database.base import Base
from app.models import *  # noqa: F401,F403
from app.database.session import engine


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
