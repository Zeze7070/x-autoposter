from backend.app.database import init_db
from backend.cli.main import app

if __name__ == "__main__":
    init_db()   # 👈 creates tables if they don't exist
    app()
