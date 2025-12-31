from backend.app.database import engine
from backend.app.models import Base

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully.")
