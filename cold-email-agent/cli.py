#!/usr/bin/env python3
"""
Cold Email Agent CLI
Command-line interface for the Cold Email Agent.
"""

import argparse
import json
import os
import sys
from dotenv import load_dotenv

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.cold_email_agent import ColdEmailAgent
from utils.config import Config


def load_recipients_from_file(file_path):
    """Load recipient information from a JSON file."""
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading recipients file: {e}")
        return None


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(description="Cold Email Agent CLI")
    parser.add_argument("--generate", action="store_true", help="Generate a cold email")
    parser.add_argument("--send", action="store_true", help="Send the generated email")
    parser.add_argument("--batch", type=str, help="Process batch emails from JSON file")
    parser.add_argument("--name", type=str, help="Recipient name")
    parser.add_argument("--email", type=str, help="Recipient email")
    parser.add_argument("--company", type=str, help="Recipient company")
    parser.add_argument("--role", type=str, help="Recipient role")
    parser.add_argument("--industry", type=str, help="Recipient industry")
    parser.add_argument(
        "--template",
        type=str,
        default="professional",
        choices=["professional", "casual", "formal"],
        help="Email template type",
    )

    args = parser.parse_args()

    # Load environment variables
    load_dotenv()

    # Initialize configuration
    config = Config()

    if not config.validate_config():
        print("Error: Missing required environment variables.")
        print(
            "Please set up your .env file with required API keys and email credentials."
        )
        return 1

    # Initialize the cold email agent
    try:
        agent = ColdEmailAgent(config)
    except Exception as e:
        print(f"Error initializing agent: {e}")
        return 1

    # Handle batch processing
    if args.batch:
        recipients = load_recipients_from_file(args.batch)
        if not recipients:
            return 1

        print(f"Processing {len(recipients)} recipients...")
        results = agent.process_batch_emails(recipients)

        for email, success in results.items():
            status = "✓ Sent" if success else "✗ Failed"
            print(f"{email}: {status}")

        return 0

    # Handle single email generation
    if args.generate:
        if not all([args.name, args.email, args.company, args.role]):
            print("Error: Missing required fields for email generation.")
            print("Required: --name, --email, --company, --role")
            return 1

        recipient_info = {
            "name": args.name,
            "email": args.email,
            "company": args.company,
            "role": args.role,
            "industry": args.industry or "General",
        }

        print(f"Generating email for {args.name} at {args.company}...")

        try:
            email_content = agent.generate_cold_email(recipient_info, args.template)

            if email_content:
                print("\n" + "=" * 60)
                print("GENERATED EMAIL:")
                print("=" * 60)
                print(email_content)
                print("=" * 60)

                if args.send:
                    lines = email_content.split("\n")
                    subject = lines[0].replace("Subject:", "").strip()
                    body = "\n".join(lines[1:]).strip()

                    print(f"\nSending email to {args.email}...")
                    success = agent.send_email(args.email, subject, body)

                    if success:
                        print("✓ Email sent successfully!")
                    else:
                        print("✗ Failed to send email.")
                        return 1
            else:
                print("Failed to generate email content.")
                return 1

        except Exception as e:
            print(f"Error: {e}")
            return 1

    if not any([args.generate, args.batch]):
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
