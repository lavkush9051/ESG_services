# app/domains/tasks/models.py
from sqlalchemy import Column, String, Integer, ForeignKey, Date, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB, ENUM
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from app.core.database import Base

class ReportingCycle(Base):
    __tablename__ = "reporting_cycles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))
    name = Column(String, nullable=False)
    status = Column(ENUM("DRAFT", "DATA_COLLECTION", "INTERNAL_REVIEW", "AUDIT", "PUBLISHED", name="cycle_status"), default="DRAFT")
    
    # Relationships
    organization = relationship("Organization", back_populates="cycles")
    tasks = relationship("Task", back_populates="cycle")

class Task(Base):
    __tablename__ = "tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cycle_id = Column(UUID(as_uuid=True), ForeignKey("reporting_cycles.id"))
    disclosure_id = Column(String, ForeignKey("disclosures.id")) # Links to Framework
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    
    status = Column(ENUM("PENDING", "IN_PROGRESS", "SUBMITTED", "APPROVED", "REJECTED", name="task_status"), default="PENDING")
    
    cycle = relationship("ReportingCycle", back_populates="tasks")
    answers = relationship("Answer", back_populates="task")

class Answer(Base):
    __tablename__ = "answers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    task_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    
    # MAGIC: This JSONB column lets you store ANY type of answer without changing the DB
    value_data = Column(JSONB, nullable=False) 
    # Example: {"value": 1200, "unit": "mtCO2e"} or {"file_url": "s3://..."}
    
    submitted_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())

    task = relationship("Task", back_populates="answers")