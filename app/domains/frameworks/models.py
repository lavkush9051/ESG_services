from sqlalchemy import Column, Integer, String, DateTime, Float, Date, ForeignKey, Time, Boolean
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.sql import func
from sqlalchemy.orm import declarative_base, relationship


Base = declarative_base()

class Framework(Base):
    __tablename__ = 'frameworks'

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    version = Column(String, nullable=False)
    description = Column(String, nullable=False)
    is_active = Column(Boolean, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    disclosures = relationship("Disclosure", back_populates="framework")
    
class Disclosure(Base):
    __tablename__ = 'disclosures'
    id = Column(String, primary_key=True)
    framework_id = Column(String, ForeignKey('frameworks.id'), nullable=False)
    code = Column(String, nullable=True)
    title = Column(String, nullable=True)
    description = Column(String, nullable=True)
    metadata_value = Column('metadata', String, nullable=True)
    
    # Relationships
    framework = relationship("Framework", back_populates="disclosures")
    questions = relationship("Question", back_populates="disclosure")

class Question(Base):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True)
    disclosure_id = Column(String, ForeignKey('disclosures.id'), nullable=False)
    text = Column(String, nullable=True)
    input_type = Column(String, nullable=True)
    unit = Column(String, nullable=True)
    validation_rules = Column(String, nullable=True)
    sort_order = Column(Integer, nullable=False)
    
    # Relationships
    disclosure = relationship("Disclosure", back_populates="questions")