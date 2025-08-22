#!/usr/bin/env python3
"""
Example usage of the Cold Email Agent
Demonstrates how to generate and send cold emails.
"""

import os
import sys
from dotenv import load_dotenv

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.cold_email_agent import ColdEmailAgent
from utils.config import Config


def main():
    """Example usage of the Cold Email Agent."""
    # Load environment variables
    load_dotenv()

    # Initialize configuration
    config = Config()

    # Check if required environment variables are set
    if not config.validate_config():
        print("Error: Missing required environment variables.")
        print("Please set up your .env file with:")
        print("- PORTIA_API_KEY")
        print("- OPENAI_API_KEY")
        print("- EMAIL_USER")
        print("- EMAIL_PASS")
        return 1

    # Initialize the cold email agent
    try:
        agent = ColdEmailAgent(config)
        print("Cold Email Agent initialized successfully!")
    except Exception as e:
        print(f"Error initializing agent: {e}")
        return 1

    # Example recipient information
    recipient_info = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "company": "Tech Innovations Inc.",
        "role": "Chief Technology Officer",
        "industry": "Technology",
    }

    print(
        f"\nGenerating cold email for {recipient_info['name']} at {recipient_info['company']}..."
    )

    # Generate cold email
    try:
        email_content = agent.generate_cold_email(
            recipient_info, template_type="professional"
        )

        if email_content:
            print("\n" + "=" * 60)
            print("GENERATED EMAIL:")
            print("=" * 60)
            print(email_content)
            print("=" * 60)

            # Ask user if they want to send the email (for demonstration only)
            # In a real application, you would handle this differently
            print("\nNote: This is a demonstration. Email sending is disabled.")
            print(
                "To send emails, uncomment the sending code and ensure proper email configuration."
            )

            # Uncomment the following lines to actually send emails (after proper configuration)
            # send_confirm = input("\nWould you like to send this email? (y/N): ")
            # if send_confirm.lower() == 'y':
            #     lines = email_content.split('\n')
            #     subject = lines[0].replace('Subject:', '').strip()
            #     body = '\n'.join(lines[1:]).strip()
            #
            #     success = agent.send_email(recipient_info['email'], subject, body)
            #     if success:
            #         print("Email sent successfully!")
            #     else:
            #         print("Failed to send email.")

        else:
            print("Failed to generate email content.")
            return 1

    except Exception as e:
        print(f"Error generating email: {e}")
        return 1

    print("\nExample completed successfully!")
    return 0


if __name__ == "__main__":
    exit(main())
