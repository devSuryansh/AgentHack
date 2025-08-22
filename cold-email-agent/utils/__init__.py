"""
Utilities module for Cold Email Agent.
Contains helper functions and utility classes.
"""

from .config import Config
from .email_sender import EmailSender

try:
    from .database import DatabaseManager

    DATABASE_AVAILABLE = True
    __all__ = ["Config", "EmailSender", "DatabaseManager"]
except ImportError:
    DatabaseManager = None
    DATABASE_AVAILABLE = False
    __all__ = ["Config", "EmailSender"]
