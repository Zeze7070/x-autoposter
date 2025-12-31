import time
from datetime import datetime
from backend.app.drafts import list_drafts
from backend.app.twitter import post_tweet
from backend.app.database import SessionLocal
from backend.app.models import ReviewPost


def auto_post(interval_seconds: int):
    print(f"⏳ Auto-posting every {interval_seconds} seconds")

    while True:
        drafts = list_drafts()
        if drafts:
            post = drafts[0]
            post_tweet(post["content"])

            db = SessionLocal()
            obj = db.query(ReviewPost).get(post["id"])
            obj.status = "posted"
            db.commit()

            print(f"✅ Posted: {post['content'][:50]}...")

        else:
            print("⚠️ No drafts available")

        time.sleep(interval_seconds)
