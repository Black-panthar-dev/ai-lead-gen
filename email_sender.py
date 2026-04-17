import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Union

class EmailSender:
    def __init__(self, smtp_server: str = None, port: int = None, sender_email: str = None, password: str = None):
        """
        Initialize email sender with SMTP configuration
        Defaults to Gmail SMTP settings, but can be customized
        """
        self.smtp_server = smtp_server or os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.port = port or int(os.getenv("SMTP_PORT", 587))
        self.sender_email = sender_email or os.getenv("SENDER_EMAIL")
        self.password = password or os.getenv("SENDER_PASSWORD")

    def send_email(self, recipient: str, subject: str, body: str) -> Dict:
        """
        Send email to recipient with given subject and body
        """
        try:
            if not self.sender_email or not self.password:
                return {"status": "error", "message": "Email credentials not configured"}
            
            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.sender_email
            message["To"] = recipient
            
            # Attach body
            part = MIMEText(body, "plain")
            message.attach(part)
            
            # Send email via SMTP
            with smtplib.SMTP(self.smtp_server, self.port) as server:
                server.starttls()
                server.login(self.sender_email, self.password)
                server.sendmail(self.sender_email, recipient, message.as_string())
            
            return {"status": "success", "message": f"Email sent to {recipient}"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

# Default instance
_sender = EmailSender()

def send_email(recipient: str, subject: str, body: str) -> Union[Dict, str]:
    """
    Send email using default sender instance
    """
    return _sender.send_email(recipient, subject, body)

def configure_sender(smtp_server: str, port: int, sender_email: str, password: str):
    """
    Configure the default email sender
    """
    global _sender
    _sender = EmailSender(smtp_server, port, sender_email, password)

def send_bulk_emails(recipients: list, subject: str, body: str) -> Dict:
    """
    Send emails to multiple recipients
    """
    try:
        results = []
        for recipient in recipients:
            result = send_email(recipient, subject, body)
            results.append({"recipient": recipient, "result": result})
        return {"status": "completed", "results": results}
    except Exception as e:
        return {"status": "error", "message": str(e)}
