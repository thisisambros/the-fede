from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class BuyerPersona(Base):
    """
    Represents a buyer persona - ideal customer profile.
    """
    __tablename__ = "buyer_personas"

    id = Column(Integer, primary_key=True, index=True)

    # Basic info
    name = Column(String(255), nullable=False)  # e.g., "Head of Digital Transformation"
    description = Column(Text)

    # Professional criteria
    job_titles = Column(JSON, default=list)  # List of possible job titles
    seniority_levels = Column(JSON, default=list)  # e.g., ["Director", "VP", "C-Level"]
    departments = Column(JSON, default=list)  # e.g., ["IT", "Digital", "Innovation"]

    # Company criteria
    target_industries = Column(JSON, default=list)  # e.g., ["Fashion", "Retail"]
    company_sizes = Column(JSON, default=list)  # e.g., ["medium", "enterprise"]
    company_types = Column(JSON, default=list)  # e.g., ["B2C", "D2C"]

    # Pain points and value props
    pain_points = Column(JSON, default=list)
    value_propositions = Column(JSON, default=list)

    # Keywords for matching
    keywords = Column(JSON, default=list)  # Keywords to look for in profiles

    # Priority
    priority = Column(Integer, default=50)  # 0-100

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<BuyerPersona(id={self.id}, name='{self.name}')>"
