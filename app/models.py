from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Text, Enum
import enum

Base = declarative_base()

class ReelStatus(str, enum.Enum):
    pending = "pending"
    scheduled = "scheduled"
    published = "published"
    failed = "failed"

class Reel(Base):
    __tablename__ = "reels"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)    # S3 key o URL
    caption = Column(Text, nullable=True)
    scheduled_time = Column(DateTime, nullable=True)
    status = Column(Enum(ReelStatus), default=ReelStatus.pending)
    container_id = Column(String, nullable=True)
    ig_media_id = Column(String, nullable=True)
    logs = Column(Text, nullable=True)
