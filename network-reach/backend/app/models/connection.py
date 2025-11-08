from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Connection(Base):
    """
    Represents a connection/relationship between two people.
    """
    __tablename__ = "connections"

    id = Column(Integer, primary_key=True, index=True)

    # The two people in the connection
    source_person_id = Column(Integer, ForeignKey("persons.id"), nullable=False, index=True)
    target_person_id = Column(Integer, ForeignKey("persons.id"), nullable=False, index=True)

    # Relationship metadata
    relationship_type = Column(String(50))  # colleague, friend, family, acquaintance, etc.
    strength_score = Column(Float, default=0.5)  # 0.0 to 1.0, how strong the connection is

    # Source of the connection
    source_platform = Column(String(50))  # linkedin, gmail, whatsapp, manual, etc.

    # Interaction data
    last_interaction_date = Column(DateTime)
    interaction_frequency = Column(String(20))  # daily, weekly, monthly, rarely, never
    interaction_count = Column(Integer, default=0)

    # Additional metadata
    notes = Column(String(1000))
    tags = Column(JSON, default=list)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # source_person = relationship("Person", foreign_keys=[source_person_id], back_populates="connections_out")
    # target_person = relationship("Person", foreign_keys=[target_person_id], back_populates="connections_in")

    def __repr__(self):
        return f"<Connection(id={self.id}, source={self.source_person_id}, target={self.target_person_id}, type='{self.relationship_type}')>"
