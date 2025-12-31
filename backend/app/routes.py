from fastapi import APIRouter
from backend.app.drafts import (
    generate_draft,
    update_draft,
    submit_for_review,
    list_drafts
)
from backend.app.review import approve_post, reject_post
from backend.app.twitter import post_tweet
from backend.app.database import SessionLocal
from backend.app.models import Token

router = APIRouter()

# Generate draft using AI
@router.post("/drafts/generate")
def generate_draft():
    return generate_draft()

# Get all drafts
@router.get("/drafts")
def get_drafts():
    return list_drafts()

# Update draft
@router.put("/drafts/{post_id}")
def edit_draft(post_id: int, data: dict):
    return update_draft(post_id, data["content"])

# Submit for review
@router.post("/drafts/{post_id}/submit")
def submit(post_id: int):
    return submit_for_review(post_id)

# Approve + post
@router.post("/reviews/{post_id}/approve")
def approve(post_id: int):
    post = approve_post(post_id)
    db = SessionLocal()
    token = db.query(Token).first()
    post_tweet(token.access_token, post.content)
    return {"status": "posted"}

# Reject
@router.post("/reviews/{post_id}/reject")
def reject(post_id: int):
    return reject_post(post_id)
