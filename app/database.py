import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Read Database URL from Environment Variable, or default to PostgreSQL / SQLite fallback
# Format for PostgreSQL: postgresql://<user>:<password>@<host>:<port>/<dbname>
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:postgres@localhost:5432/smile_db"
)

# Fallback mechanism: if postgresql library isn't active locally yet, support sqlite for local testing
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)

# 2. SessionLocal factory - produces independent DB session instances per request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. Base class for defining database models
Base = declarative_base()

def get_db():
    """
    FastAPI Dependency helper that creates a clean database session for each request,
    and closes it automatically after request completes.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()