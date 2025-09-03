from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models import Meeting, User
from ..schemas import MeetingCreate, MeetingOut
from ..tasks import enqueue_summarization


router = APIRouter(prefix="/meetings", tags=["meetings"])


@router.get("/", response_model=list[MeetingOut])
def list_meetings(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    meetings = db.query(Meeting).filter(Meeting.owner_id == current_user.id).order_by(Meeting.created_at.desc()).all()
    return meetings


@router.post("/", response_model=MeetingOut)
def create_meeting(meeting_in: MeetingCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    meeting = Meeting(owner_id=current_user.id, title=meeting_in.title, transcript=meeting_in.transcript, status="queued")
    db.add(meeting)
    db.commit()
    db.refresh(meeting)
    enqueue_summarization(meeting.id)
    return meeting


@router.get("/{meeting_id}", response_model=MeetingOut)
def get_meeting(meeting_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    meeting = db.get(Meeting, meeting_id)
    if not meeting or meeting.owner_id != current_user.id:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return meeting


