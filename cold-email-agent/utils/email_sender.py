"""
Email sending utilities for Cold Email Agent.
Handles SMTP configuration and email sending functionality.
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
from utils.config import Config


class EmailSender:
    """Handles email sending functionality."""

    def __init__(self, config: Config):
        """Initialize EmailSender with configuration."""
        self.config = config
        self.email_config = config.get_email_config()

    def send_email(
        self,
        recipient_email: str,
        subject: str,
        content: str,
        content_type: str = "plain",
    ) -> bool:
        """
        Send an email to the specified recipient.

        Args:
            recipient_email: Email address of the recipient
            subject: Email subject line
            content: Email body content
            content_type: Content type ('plain' or 'html')

        Returns:
            True if email was sent successfully, False otherwise
        """
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.email_config["user"]
            message["To"] = recipient_email

            # Create the plain-text and HTML version of your message
            text_part = MIMEText(content, content_type)
            message.attach(text_part)

            # Create secure connection with server and send email
            context = ssl.create_default_context()

            with smtplib.SMTP(
                self.email_config["smtp_server"], self.email_config["smtp_port"]
            ) as server:
                server.starttls(context=context)
                server.login(self.email_config["user"], self.email_config["password"])

                text = message.as_string()
                server.sendmail(self.email_config["user"], recipient_email, text)

            print(f"Email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            print(f"Error sending email to {recipient_email}: {e}")
            return False

    def send_html_email(
        self,
        recipient_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None,
    ) -> bool:
        """
        Send an HTML email with optional plain text fallback.

        Args:
            recipient_email: Email address of the recipient
            subject: Email subject line
            html_content: HTML email body content
            text_content: Plain text fallback content

        Returns:
            True if email was sent successfully, False otherwise
        """
        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.email_config["user"]
            message["To"] = recipient_email

            # Create the plain-text and HTML version
            if text_content:
                text_part = MIMEText(text_content, "plain")
                message.attach(text_part)

            html_part = MIMEText(html_content, "html")
            message.attach(html_part)

            # Create secure connection and send email
            context = ssl.create_default_context()

            with smtplib.SMTP(
                self.email_config["smtp_server"], self.email_config["smtp_port"]
            ) as server:
                server.starttls(context=context)
                server.login(self.email_config["user"], self.email_config["password"])

                text = message.as_string()
                server.sendmail(self.email_config["user"], recipient_email, text)

            print(f"HTML email sent successfully to {recipient_email}")
            return True

        except Exception as e:
            print(f"Error sending HTML email to {recipient_email}: {e}")
            return False

    def test_connection(self) -> bool:
        """
        Test the email server connection.

        Returns:
            True if connection is successful, False otherwise
        """
        try:
            context = ssl.create_default_context()

            with smtplib.SMTP(
                self.email_config["smtp_server"], self.email_config["smtp_port"]
            ) as server:
                server.starttls(context=context)
                server.login(self.email_config["user"], self.email_config["password"])

            print("Email server connection test successful")
            return True

        except Exception as e:
            print(f"Email server connection test failed: {e}")
            return False
