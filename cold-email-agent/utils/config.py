"""
Configuration management for Cold Email Agent.
Handles environment variables and application settings.
"""

import os
from typing import Optional


class Config:
    """Configuration class to manage application settings."""

    def __init__(self):
        """Initialize configuration from environment variables."""
        # API Keys
        self.portia_api_key = os.getenv("PORTIA_API_KEY")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")

        # Email Configuration
        self.email_user = os.getenv("EMAIL_USER")
        self.email_pass = os.getenv("EMAIL_PASS")
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))

        # Database Configuration
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///cold_email_agent.db")

        # Application Settings
        self.debug = os.getenv("DEBUG", "False").lower() == "true"
        self.log_level = os.getenv("LOG_LEVEL", "INFO")

    def validate_config(self) -> bool:
        """
        Validate that all required configuration is present.

        Returns:
            True if all required config is present, False otherwise
        """
        required_vars = [
            ("PORTIA_API_KEY", self.portia_api_key),
            ("OPENAI_API_KEY", self.openai_api_key),
            ("EMAIL_USER", self.email_user),
            ("EMAIL_PASS", self.email_pass),
        ]

        missing_vars = []
        for var_name, var_value in required_vars:
            if not var_value:
                missing_vars.append(var_name)

        if missing_vars:
            print(f"Missing required environment variables: {', '.join(missing_vars)}")
            return False

        return True

    def get_email_config(self) -> dict:
        """Get email configuration as dictionary."""
        return {
            "user": self.email_user,
            "password": self.email_pass,
            "smtp_server": self.smtp_server,
            "smtp_port": self.smtp_port,
        }

    def get_api_keys(self) -> dict:
        """Get API keys as dictionary."""
        return {
            "portia_api_key": self.portia_api_key,
            "openai_api_key": self.openai_api_key,
        }
