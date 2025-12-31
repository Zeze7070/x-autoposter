from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from datetime import datetime
from backend.app.database import Base


# ----------------------------
# OAuth Token Storage
# ----------------------------
class Token(Base):
    __tablename__ = "tokens"

    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)
    access_token = Column(String, nullable=False)
    refresh_token = Column(String)
    expires_at = Column(DateTime, nullable=False)
    rate_limit_remaining = Column(Integer, default=0)


# ----------------------------
# OAuth PKCE State
# ----------------------------
class OAuthState(Base):
    __tablename__ = "oauth_state"

    id = Column(Integer, primary_key=True)
    state = Column(String, unique=True, index=True)
    verifier = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


# ----------------------------
# Drafts waiting for review
# ----------------------------
class ReviewPost(Base):
    __tablename__ = "review_posts"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    content_hash = Column(String, unique=True)
    status = Column(String, default="draft")
    created_at = Column(DateTime, default=datetime.utcnow)
# ----------------------------
# Memory (AI context)
# ----------------------------
class Memory(Base):
    __tablename__ = "memory"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

