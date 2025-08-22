#!/usr/bin/env python3
"""
Cold Email Agent - Main Entry Point
A Python application for automated cold email generation and sending using AI.
"""

import os
import sys
from dotenv import load_dotenv

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.cold_email_agent import ColdEmailAgent
from utils.config import Config


def main():
    """Main entry point for the Cold Email Agent application."""
    # Load environment variables
    load_dotenv()

    # Initialize configuration
    config = Config()

    # Validate required environment variables
    if not config.validate_config():
        print(
            "Error: Missing required environment variables. Please check your .env file."
        )
        return 1

    # Initialize the cold email agent
    agent = ColdEmailAgent(config)

    print("Cold Email Agent initialized successfully!")
    print("Ready to generate and send personalized cold emails.")

    # TODO: Add CLI interface or web interface here

    return 0


if __name__ == "__main__":
    exit(main())
