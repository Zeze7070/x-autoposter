from backend.app.database import SessionLocal
from backend.app.models import Memory

def save_memory(text, feedback="neutral"):
    db = SessionLocal()
    db.add(Memory(content=text, feedback=feedback))
    db.commit()

def get_memory():
    db = SessionLocal()
    return [m.content for m in db.query(Memory).all()]