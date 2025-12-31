from datetime import datetime
import hashlib
from backend.app.database import SessionLocal
from backend.app.models import ReviewPost
from backend.app.ai_engine import generate_text


def _hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def generate_draft():
    db = SessionLocal()

    text = generate_text()
    text_hash = _hash(text)

    existing = db.query(ReviewPost).filter_by(content_hash=text_hash).first()
    if existing:
        return {
            "id": existing.id,
            "content": existing.content,
            "status": existing.status,
            "duplicate": True,
        }

    draft = ReviewPost(
        content=text,
        content_hash=text_hash,
        status="draft"
    )

    db.add(draft)
    db.commit()
    db.refresh(draft)

    return {
        "id": draft.id,
        "content": draft.content,
        "status": draft.status,
    }


def list_drafts():
    db = SessionLocal()
    return [
        {
            "id": d.id,
            "content": d.content,
            "status": d.status,
        }
        for d in db.query(ReviewPost).filter_by(status="draft").all()
    ]


def update_draft(post_id: int, content: str):
    db = SessionLocal()
    post = db.query(ReviewPost).filter_by(id=post_id).first()

    if not post:
        return None

    post.content = content
    post.content_hash = _hash(content)
    post.updated_at = datetime.utcnow()
    db.commit()

    return {
        "id": post.id,
        "content": post.content,
        "status": post.status,
    }
def submit_for_review(post_id: int):
    db = SessionLocal()
    post = db.query(ReviewPost).get(post_id)

    if not post:
        return None

    post.status = "pending"
    db.commit()
    db.refresh(post)

    return post
