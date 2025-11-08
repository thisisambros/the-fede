from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Person(Base):
    """
    Represents a person in the network.
    Aggregates contact information from multiple sources.
    """
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)

    # Basic info
    name = Column(String(255), nullable=False, index=True)
    first_name = Column(String(100))
    last_name = Column(String(100))

    # Contact information
    emails = Column(JSON, default=list)  # List of email addresses
    phones = Column(JSON, default=list)  # List of phone numbers

    # Professional info
    current_company = Column(String(255), index=True)
    current_role = Column(String(255))
    industry = Column(String(100))
    location = Column(String(255))

    # Social profiles
    linkedin_url = Column(String(500))
    linkedin_id = Column(String(100), index=True)
    twitter_handle = Column(String(100))
    twitter_id = Column(String(100))

    # Data sources
    sources = Column(JSON, default=list)  # List of sources: ["linkedin", "gmail", "whatsapp"]

    # Network metadata
    network_distance = Column(Integer, default=0)  # 0 = you, 1 = direct, 2 = second degree, etc.
    relationship_strength = Column(Integer, default=0)  # 0-100 score

    # Additional data
    bio = Column(Text)
    tags = Column(JSON, default=list)
    custom_fields = Column(JSON, default={})

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_synced_at = Column(DateTime)

    # Relationships
    # connections_out = relationship("Connection", foreign_keys="[Connection.source_person_id]", back_populates="source_person")
    # connections_in = relationship("Connection", foreign_keys="[Connection.target_person_id]", back_populates="target_person")
    # outreaches = relationship("Outreach", back_populates="person")

    def __repr__(self):
        return f"<Person(id={self.id}, name='{self.name}', company='{self.current_company}')>"
