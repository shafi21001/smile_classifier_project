from app.database import engine, Base, SessionLocal
from app.models import ClassificationHistory
import os

# For local testing if PostgreSQL isn't running yet on your local machine,
# we can set SQLite temporary fallback URL:
os.environ["DATABASE_URL"] = "sqlite:///./test_smile.db"

# Re-import engine after setting fallback env for testing
from app.database import engine, SessionLocal

def test_db_setup():
    print("1. Creating database tables if they do not exist...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

    print("2. Opening Database Session...")
    db = SessionLocal()

    try:
        # Create a sample record
        sample_record = ClassificationHistory(
            image_path="app/static/uploads/sample.jpg",
            resultant_class="Smiling",
            confidence=95.8
        )
        
        db.add(sample_record)
        db.commit()
        db.refresh(sample_record)
        print(f"3. Record inserted successfully! ID: {sample_record.id}")

        # Query the record
        records = db.query(ClassificationHistory).all()
        print(f"4. Retrieved {len(records)} record(s) from database:")
        for r in records:
            print(f"   - ID: {r.id} | Class: {r.resultant_class} | Path: {r.image_path} | Date: {r.created_at}")

    finally:
        db.close()
        print("Database session closed.")

if __name__ == "__main__":
    test_db_setup()