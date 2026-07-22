import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Default to SQLite for local testing (zero password setup required)
# In Docker (Phase 6), Docker Compose will set DATABASE_URL to PostgreSQL automatically.
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "sqlite:///./smile_db.db"
)

# 2. Configure engine based on database type
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL, 
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(DATABASE_URL)

# 3. Create SessionLocal factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Declarative Base
Base = declarative_base()

def get_db():
    """
    FastAPI Dependency helper that yields a DB session and closes it after the request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()