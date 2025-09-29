from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from models import User, Email
import smtplib
from email.mime.text import MIMEText
import os

router = APIRouter()

_mailhog_raw = os.getenv("MAILHOG_SMTP", "mailhog")
# Support formats: "host" or "host:port"
if ":" in _mailhog_raw:
    host_part, port_part = _mailhog_raw.split(":", 1)
    MAILHOG_HOST = host_part
    try:
        MAILHOG_PORT = int(port_part)
    except ValueError:
        MAILHOG_PORT = int(os.getenv("MAILHOG_PORT", 1025))
else:
    MAILHOG_HOST = _mailhog_raw
    MAILHOG_PORT = int(os.getenv("MAILHOG_PORT", 1025))

@router.post("/send-email/{user_id}")
def send_email(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}

    subject = "Welcome to our service"
    body = f"""
    Hello {user.email},

    This is a test email.

    <img src="http://localhost:8000/track/open/{{email_id}}" width="1" height="1" />

    Click here: <a href="http://localhost:8000/track/click/{{email_id}}?url=https://google.com">Google</a>
    """

    # Save email record
    email_record = Email(subject=subject, body=body, user_id=user.id)
    db.add(email_record)
    db.commit()
    db.refresh(email_record)

    # Replace {email_id} with real id
    body = body.replace("{email_id}", str(email_record.id))

    # Send via MailHog SMTP
    msg = MIMEText(body, "html")
    msg["Subject"] = subject
    msg["From"] = "noreply@test.com"
    msg["To"] = user.email

    with smtplib.SMTP(MAILHOG_HOST, MAILHOG_PORT) as server:
        server.sendmail(msg["From"], [msg["To"]], msg.as_string())

    return {"message": "Email sent", "email_id": email_record.id}
