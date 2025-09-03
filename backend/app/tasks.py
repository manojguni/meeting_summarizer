import os
from celery import Celery
from sqlalchemy.orm import Session

from .core.config import settings
from .db import SessionLocal
from .models import Meeting


celery_app = Celery(
    __name__,
    broker=settings.redis_url,
    backend=settings.redis_url,
)


def _summarize_text_with_openai(text: str) -> str:
    api_key = settings.openai_api_key
    if not api_key:
        # Fallback deterministic mock for local/dev if key not provided
        return (text[:500] + "...") if len(text) > 500 else text
    try:
        import httpx

        prompt = (
            "Summarize the following meeting transcript in 5 concise bullet points. "
            "Focus on decisions, action items, owners, and deadlines.\n\n" + text[:8000]
        )
        headers = {"Authorization": f"Bearer {api_key}"}
        # Using OpenAI Chat Completions API-compatible endpoint
        json_payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "You are a world-class meeting summarizer."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.2,
            "max_tokens": 500,
        }
        with httpx.Client(timeout=60) as client:
            resp = client.post("https://api.openai.com/v1/chat/completions", headers=headers, json=json_payload)
            resp.raise_for_status()
            data = resp.json()
        content = data["choices"][0]["message"]["content"].strip()
        return content
    except Exception as exc:  # noqa: BLE001
        return f"Summarization failed: {exc}"


@celery_app.task(name="tasks.summarize_meeting")
def summarize_meeting(meeting_id: int) -> None:
    db: Session = SessionLocal()
    try:
        meeting = db.get(Meeting, meeting_id)
        if not meeting:
            return
        meeting.status = "processing"
        db.commit()

        summary = _summarize_text_with_openai(meeting.transcript)
        meeting.summary = summary
        meeting.status = "completed" if not summary.startswith("Summarization failed") else "failed"
        db.commit()
    finally:
        db.close()


def enqueue_summarization(meeting_id: int) -> None:
    summarize_meeting.delay(meeting_id)


