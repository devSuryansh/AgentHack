"""
Cold Email Agent Module
Handles AI-powered cold email generation and management.
"""

from typing import Dict, List, Optional
from openai import OpenAI
from utils.config import Config
from utils.email_sender import EmailSender


class ColdEmailAgent:
    """Main agent class for generating and sending cold emails."""

    def __init__(self, config: Config):
        """Initialize the Cold Email Agent with configuration."""
        self.config = config
        self.email_sender = EmailSender(config)

        # Try to initialize database manager
        try:
            from utils.database import DatabaseManager

            self.db_manager = DatabaseManager(config)
        except ImportError:
            print(
                "Warning: Database functionality not available (sqlite3 module not found)"
            )
            self.db_manager = None

        # Initialize OpenAI client
        self.openai_client = OpenAI(api_key=config.openai_api_key)

        # Initialize Portia AI (placeholder - depends on actual API)
        self.portia_client = self._init_portia_client()

    def _init_portia_client(self):
        """Initialize Portia AI client."""
        # TODO: Replace with actual Portia AI initialization
        # This is a placeholder until we have the actual Portia AI SDK documentation
        return None

    def generate_cold_email(
        self, recipient_info: Dict[str, str], template_type: str = "professional"
    ) -> str:
        """
        Generate a personalized cold email using AI.

        Args:
            recipient_info: Dictionary containing recipient information
            template_type: Type of email template to use

        Returns:
            Generated email content as string
        """
        prompt = self._build_email_prompt(recipient_info, template_type)

        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional cold email writer.",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=500,
                temperature=0.7,
            )

            email_content = response.choices[0].message.content.strip()

            # Store in database for tracking (if available)
            if self.db_manager:
                self.db_manager.store_email(recipient_info, email_content)

            return email_content

        except Exception as e:
            print(f"Error generating email: {e}")
            return None

    def _build_email_prompt(
        self, recipient_info: Dict[str, str], template_type: str
    ) -> str:
        """Build the prompt for AI email generation."""
        name = recipient_info.get("name", "there")
        company = recipient_info.get("company", "")
        role = recipient_info.get("role", "")
        industry = recipient_info.get("industry", "")

        prompt = f"""
        Write a personalized cold email for the following recipient:
        Name: {name}
        Company: {company}
        Role: {role}
        Industry: {industry}
        
        Email type: {template_type}
        
        The email should be:
        - Professional and respectful
        - Personalized based on the recipient information
        - Clear about the value proposition
        - Include a specific call-to-action
        - Keep it concise (under 200 words)
        
        Format the email with proper subject line and body.
        """

        return prompt

    def send_email(self, recipient_email: str, subject: str, content: str) -> bool:
        """
        Send an email to the specified recipient.

        Args:
            recipient_email: Email address of the recipient
            subject: Email subject line
            content: Email body content

        Returns:
            True if email was sent successfully, False otherwise
        """
        return self.email_sender.send_email(recipient_email, subject, content)

    def process_batch_emails(self, recipients: List[Dict[str, str]]) -> Dict[str, bool]:
        """
        Process a batch of emails for multiple recipients.

        Args:
            recipients: List of recipient information dictionaries

        Returns:
            Dictionary mapping recipient emails to success status
        """
        results = {}

        for recipient in recipients:
            email_content = self.generate_cold_email(recipient)

            if email_content:
                # Extract subject line (assuming it's the first line)
                lines = email_content.split("\n")
                subject = lines[0].replace("Subject:", "").strip()
                body = "\n".join(lines[1:]).strip()

                success = self.send_email(recipient.get("email"), subject, body)
                results[recipient.get("email")] = success
            else:
                results[recipient.get("email")] = False

        return results
