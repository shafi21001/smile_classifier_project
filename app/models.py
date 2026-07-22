from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base

class ClassificationHistory(Base):
    """
    SQLAlchemy ORM Model representing the classification_history database table.
    """
    __tablename__ = "classification_history"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    image_path = Column(String, nullable=False)
    resultant_class = Column(String, nullable=False)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<ClassificationHistory(id={self.id}, class='{self.resultant_class}', path='{self.image_path}')>"