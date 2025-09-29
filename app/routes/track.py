from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import Response, RedirectResponse
from sqlalchemy.orm import Session
from db import get_db
from models import Email, TrackingEvent
from datetime import datetime

router = APIRouter()

# 1x1 transparent GIF (binary)
_PIXEL_GIF = (
    b'GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;'
)


@router.get("/track/open/{email_id}")
def track_open(email_id: int, request: Request, db: Session = Depends(get_db)):
    """Record an open event and return a 1x1 transparent GIF."""
    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        # Return a 1x1 transparent pixel even if not found to avoid leaking info
        return Response(content=_PIXEL_GIF, media_type="image/gif")

    evt = TrackingEvent(email_id=email.id, event_type="open", created_at=datetime.utcnow())
    db.add(evt)
    db.commit()

    return Response(content=_PIXEL_GIF, media_type="image/gif")


@router.get("/track/click/{email_id}")
def track_click(email_id: int, url: str | None = None, db: Session = Depends(get_db)):
    """Record a click event then redirect to the provided URL.

    Query param: url (required)
    """
    if not url:
        raise HTTPException(status_code=400, detail="Missing 'url' query parameter")

    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        # If email not found, still redirect so links don't break
        return RedirectResponse(url)

    evt = TrackingEvent(email_id=email.id, event_type="click", created_at=datetime.utcnow())
    db.add(evt)
    db.commit()

    return RedirectResponse(url)

