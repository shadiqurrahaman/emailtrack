from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from models import Email, TrackingEvent

router = APIRouter()

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    total_emails = db.query(Email).count()
    total_opens = db.query(TrackingEvent).filter(TrackingEvent.event_type == "open").count()
    total_clicks = db.query(TrackingEvent).filter(TrackingEvent.event_type == "click").count()

    return {
        "emails_sent": total_emails,
        "opens": total_opens,
        "clicks": total_clicks
    }
