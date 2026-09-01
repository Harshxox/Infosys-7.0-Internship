"""
 * Project Name : Billing Platform
 * File Name    : session.py
 * Authors      : Harshdeep Sharma, Anush Jowin A
 * Date         : 28 August 2026
 * Description  : Configures database connections, session management, and schema initialization.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.settings import settings

engine = create_engine(settings.database_url, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
