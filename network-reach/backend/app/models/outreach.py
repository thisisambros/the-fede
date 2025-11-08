from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()


class PipelineStage(str, enum.Enum):
    """Pipeline stages for outreach"""
    IDENTIFIED = "identified"
    INTRODUCTION_REQUESTED = "introduction_requested"
    CONTACTED = "contacted"
    IN_DISCUSSION = "in_discussion"
    QUALIFIED = "qualified"
    DISQUALIFIED = "disqualified"


class Outreach(Base):
    """
    Represents an outreach attempt/campaign to a person.
    Tracks progress through the sales pipeline.
    """
    __tablename__ = "outreaches"

    id = Column(Integer, primary_key=True, index=True)

    # Target person
    person_id = Column(Integer, ForeignKey("persons.id"), nullable=False, index=True)

    # Network metadata
    network_distance = Column(Integer, default=1)  # How many hops away
    introduction_path = Column(JSON, default=list)  # List of person IDs forming the path

    # Pipeline management
    pipeline_stage = Column(SQLEnum(PipelineStage), default=PipelineStage.IDENTIFIED, index=True)
    pipeline_position = Column(Integer, default=0)  # For ordering in Kanban

    # Outreach details
    outreach_reason = Column(Text)  # Why are we reaching out
    value_proposition = Column(Text)  # What's in it for them

    # Matched buyer persona
    buyer_persona_id = Column(Integer, ForeignKey("buyer_personas.id"))

    # Activity tracking
    last_contacted_at = Column(DateTime)
    next_action = Column(String(500))
    next_action_date = Column(DateTime)

    # Communication history
    notes = Column(Text)
    activities = Column(JSON, default=list)  # List of activity objects
    # Activity schema: {type: "email/call/meeting", date: "...", summary: "...", outcome: "..."}

    # Introduction tracking
    introduction_requested_from = Column(Integer, ForeignKey("persons.id"))  # Who we asked for intro
    introduction_requested_at = Column(DateTime)
    introduction_received = Column(Boolean, default=False)

    # Outcome
    qualified = Column(Boolean, default=None, nullable=True)
    disqualification_reason = Column(Text)
    deal_value = Column(Integer)  # Potential deal value
    closed_at = Column(DateTime)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # person = relationship("Person", foreign_keys=[person_id], back_populates="outreaches")
    # buyer_persona = relationship("BuyerPersona")
    # introducer = relationship("Person", foreign_keys=[introduction_requested_from])

    def __repr__(self):
        return f"<Outreach(id={self.id}, person_id={self.person_id}, stage='{self.pipeline_stage}')>"
