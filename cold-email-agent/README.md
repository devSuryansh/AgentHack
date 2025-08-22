# Cold Email Agent

An AI-powered Python application for generating and sending personalized cold emails using Portia AI and OpenAI.

## Features

- **AI-Powered Email Generation**: Uses OpenAI GPT models to generate personalized cold emails
- **Portia AI Integration**: Leverages Portia AI for enhanced email personalization
- **Automated Email Sending**: SMTP integration for automated email delivery
- **Database Tracking**: SQLite database for tracking emails, campaigns, and responses
- **Batch Processing**: Support for processing multiple recipients at once
- **Campaign Management**: Organize emails into campaigns for better tracking

## Project Structure

```
cold-email-agent/
├── main.py                 # Main entry point
├── agent/                  # AI agent logic
│   ├── __init__.py
│   └── cold_email_agent.py # Core agent implementation
├── utils/                  # Helper functions
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── email_sender.py    # Email sending utilities
│   └── database.py        # Database operations
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (create from template)
└── README.md             # This file
```

## Setup

### 1. Create Virtual Environment

The project uses a Python virtual environment with the specified interpreter:

```bash
cd cold-email-agent
# Virtual environment is already created with:
# ~/.cache/pypoetry/virtualenvs/portia-ai-2JkFiY-f-py3.13/bin/python -m venv venv
```

### 2. Activate Virtual Environment

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the `.env` file and fill in your API keys and email credentials:

```bash
# Edit .env file with your actual credentials
PORTIA_API_KEY=your_portia_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
EMAIL_USER=your_email@example.com
EMAIL_PASS=your_email_password_or_app_password
```

### 5. Run the Application

```bash
python main.py
```

## Configuration

### Required Environment Variables

- `PORTIA_API_KEY`: Your Portia AI API key
- `OPENAI_API_KEY`: Your OpenAI API key
- `EMAIL_USER`: Your email address for sending emails
- `EMAIL_PASS`: Your email password or app-specific password

### Optional Environment Variables

- `SMTP_SERVER`: SMTP server (default: smtp.gmail.com)
- `SMTP_PORT`: SMTP port (default: 587)
- `DATABASE_URL`: Database URL (default: sqlite:///cold_email_agent.db)
- `DEBUG`: Enable debug mode (default: False)
- `LOG_LEVEL`: Logging level (default: INFO)

## Usage

### Basic Email Generation

```python
from agent import ColdEmailAgent
from utils import Config

# Initialize
config = Config()
agent = ColdEmailAgent(config)

# Generate email
recipient_info = {
    'name': 'John Doe',
    'email': 'john@example.com',
    'company': 'Acme Corp',
    'role': 'CTO',
    'industry': 'Technology'
}

email_content = agent.generate_cold_email(recipient_info)
print(email_content)
```

### Batch Processing

```python
recipients = [
    {
        'name': 'Alice Smith',
        'email': 'alice@company1.com',
        'company': 'Company 1',
        'role': 'CEO',
        'industry': 'Finance'
    },
    {
        'name': 'Bob Johnson',
        'email': 'bob@company2.com',
        'company': 'Company 2',
        'role': 'VP Engineering',
        'industry': 'Technology'
    }
]

results = agent.process_batch_emails(recipients)
for email, success in results.items():
    print(f"{email}: {'Sent' if success else 'Failed'}")
```

## Development

### Testing Email Connection

```python
from utils import Config, EmailSender

config = Config()
email_sender = EmailSender(config)

# Test connection
if email_sender.test_connection():
    print("Email configuration is working!")
else:
    print("Please check your email configuration.")
```

### Database Operations

```python
from utils import DatabaseManager, Config

config = Config()
db = DatabaseManager(config)

# Get email statistics
stats = db.get_email_stats()
print(f"Total emails: {stats['total_emails']}")
print(f"Response rate: {stats['response_rate']:.2f}%")
```

## Security Notes

- Never commit your `.env` file to version control
- Use app-specific passwords for Gmail/Google Workspace
- Consider using OAuth2 for production email sending
- Regularly rotate your API keys

## License

This project is for educational and development purposes. Please ensure compliance with email sending regulations and anti-spam laws in your jurisdiction.
