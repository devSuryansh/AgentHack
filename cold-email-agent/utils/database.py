"""
Database management utilities for Cold Email Agent.
Handles SQLite database operations for storing email history and tracking.
"""

try:
    import sqlite3

    SQLITE_AVAILABLE = True
except ImportError:
    SQLITE_AVAILABLE = False
    print("Warning: sqlite3 module not available. Database functionality disabled.")

import json
from datetime import datetime
from typing import Dict, List, Optional
from utils.config import Config


class DatabaseManager:
    """Manages database operations for the Cold Email Agent."""

    def __init__(self, config: Config):
        """Initialize DatabaseManager with configuration."""
        if not SQLITE_AVAILABLE:
            raise ImportError("sqlite3 module not available")

        self.config = config
        self.db_path = self._extract_db_path(config.database_url)
        self.init_database()

    def _extract_db_path(self, database_url: str) -> str:
        """Extract database path from URL."""
        if database_url.startswith("sqlite:///"):
            return database_url[10:]  # Remove 'sqlite:///' prefix
        return "cold_email_agent.db"  # Default fallback

    def init_database(self):
        """Initialize the database with required tables."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Create emails table
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS emails (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        recipient_email TEXT NOT NULL,
                        recipient_name TEXT,
                        company TEXT,
                        role TEXT,
                        industry TEXT,
                        subject TEXT NOT NULL,
                        content TEXT NOT NULL,
                        sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        status TEXT DEFAULT 'pending',
                        response_received BOOLEAN DEFAULT FALSE,
                        response_content TEXT,
                        response_at TIMESTAMP
                    )
                """
                )

                # Create campaigns table
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS campaigns (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        description TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        total_emails INTEGER DEFAULT 0,
                        sent_emails INTEGER DEFAULT 0,
                        responses_received INTEGER DEFAULT 0
                    )
                """
                )

                # Create email_campaigns junction table
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS email_campaigns (
                        email_id INTEGER,
                        campaign_id INTEGER,
                        FOREIGN KEY (email_id) REFERENCES emails (id),
                        FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
                        PRIMARY KEY (email_id, campaign_id)
                    )
                """
                )

                conn.commit()
                print("Database initialized successfully")

        except Exception as e:
            print(f"Error initializing database: {e}")

    def store_email(
        self,
        recipient_info: Dict[str, str],
        content: str,
        subject: str = "",
        status: str = "generated",
    ) -> int:
        """
        Store email information in the database.

        Args:
            recipient_info: Dictionary containing recipient information
            content: Email content
            subject: Email subject (extracted from content if empty)
            status: Email status

        Returns:
            Email ID if successful, -1 if failed
        """
        try:
            # Extract subject from content if not provided
            if not subject and content:
                lines = content.split("\n")
                for line in lines:
                    if line.strip().lower().startswith("subject:"):
                        subject = line.split(":", 1)[1].strip()
                        break

            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    INSERT INTO emails (
                        recipient_email, recipient_name, company, role, industry,
                        subject, content, status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                    (
                        recipient_info.get("email", ""),
                        recipient_info.get("name", ""),
                        recipient_info.get("company", ""),
                        recipient_info.get("role", ""),
                        recipient_info.get("industry", ""),
                        subject,
                        content,
                        status,
                    ),
                )

                email_id = cursor.lastrowid
                conn.commit()

                print(f"Email stored with ID: {email_id}")
                return email_id

        except Exception as e:
            print(f"Error storing email: {e}")
            return -1

    def update_email_status(self, email_id: int, status: str) -> bool:
        """
        Update the status of an email.

        Args:
            email_id: Email ID
            status: New status

        Returns:
            True if successful, False otherwise
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    UPDATE emails SET status = ? WHERE id = ?
                """,
                    (status, email_id),
                )

                conn.commit()
                return cursor.rowcount > 0

        except Exception as e:
            print(f"Error updating email status: {e}")
            return False

    def get_email_history(self, limit: int = 100) -> List[Dict]:
        """
        Get email history from the database.

        Args:
            limit: Maximum number of emails to retrieve

        Returns:
            List of email records
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row  # Enable column access by name
                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT * FROM emails 
                    ORDER BY sent_at DESC 
                    LIMIT ?
                """,
                    (limit,),
                )

                rows = cursor.fetchall()
                return [dict(row) for row in rows]

        except Exception as e:
            print(f"Error retrieving email history: {e}")
            return []

    def get_email_stats(self) -> Dict[str, int]:
        """
        Get email statistics.

        Returns:
            Dictionary with email statistics
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                # Total emails
                cursor.execute("SELECT COUNT(*) FROM emails")
                total_emails = cursor.fetchone()[0]

                # Sent emails
                cursor.execute('SELECT COUNT(*) FROM emails WHERE status = "sent"')
                sent_emails = cursor.fetchone()[0]

                # Responses received
                cursor.execute(
                    "SELECT COUNT(*) FROM emails WHERE response_received = TRUE"
                )
                responses = cursor.fetchone()[0]

                return {
                    "total_emails": total_emails,
                    "sent_emails": sent_emails,
                    "responses_received": responses,
                    "response_rate": (
                        (responses / sent_emails * 100) if sent_emails > 0 else 0
                    ),
                }

        except Exception as e:
            print(f"Error retrieving email statistics: {e}")
            return {}

    def create_campaign(self, name: str, description: str = "") -> int:
        """
        Create a new email campaign.

        Args:
            name: Campaign name
            description: Campaign description

        Returns:
            Campaign ID if successful, -1 if failed
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    INSERT INTO campaigns (name, description)
                    VALUES (?, ?)
                """,
                    (name, description),
                )

                campaign_id = cursor.lastrowid
                conn.commit()

                print(f"Campaign created with ID: {campaign_id}")
                return campaign_id

        except Exception as e:
            print(f"Error creating campaign: {e}")
            return -1
