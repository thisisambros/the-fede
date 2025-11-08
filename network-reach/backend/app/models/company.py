from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Company(Base):
    """
    Represents a target company.
    """
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)

    # Basic info
    name = Column(String(255), nullable=False, index=True)
    domain = Column(String(255), unique=True, index=True)
    industry = Column(String(100), index=True)
    size = Column(String(50))  # startup, small, medium, enterprise
    employee_count = Column(Integer)

    # Contact info
    headquarters_location = Column(String(255))
    website = Column(String(500))

    # Social profiles
    linkedin_url = Column(String(500))
    linkedin_id = Column(String(100))

    # Target metadata
    is_target = Column(Boolean, default=False)  # Is this a target company?
    target_priority = Column(Integer, default=0)  # 0-100, how important is this target
    target_reason = Column(Text)  # Why are we targeting this company

    # Additional data
    description = Column(Text)
    tags = Column(JSON, default=list)
    custom_fields = Column(JSON, default={})

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Company(id={self.id}, name='{self.name}', industry='{self.industry}')>"
