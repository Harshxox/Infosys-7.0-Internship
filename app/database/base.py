"""
 * Project Name : Billing Platform
 * File Name    : base.py
 * Authors      : Harshdeep Sharma, Anush Jowin A
 * Date         : 28 August 2026
 * Description  : Configures database connections, session management, and schema initialization.
"""

from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
