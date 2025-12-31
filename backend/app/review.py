from backend.app.database import SessionLocal
from backend.app.models import ReviewPost

def create_review(content: str):
    db = SessionLocal()
    post = ReviewPost(content=content)
    db.add(post)
    db.commit()
    return post

def get_pending_reviews():
    db = SessionLocal()
    drafts = (
        db.query(ReviewPost)
        .filter(ReviewPost.status == "draft")
        .all()
    )

    return [
        {
            "id": d.id,
            "content": d.content,
            "status": d.status,
        }
        for d in drafts
    ]

def approve_post(post_id: int):
    db = SessionLocal()
    post = db.query(ReviewPost).get(post_id)
    post.status = "approved"
    db.commit()
    return post

def reject_post(post_id: int):
    db = SessionLocal()
    post = db.query(ReviewPost).get(post_id)
    post.status = "rejected"
    db.commit()
    return post
