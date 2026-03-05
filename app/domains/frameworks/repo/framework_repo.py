from app.domains.frameworks.models import Framework
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError


class FrameworkRepo:
    def __init__(self, db: Session):
        self.db = db

    def get_all_frameworks(self) -> Optional[List[Framework]]:
        """Get all frameworks"""
        try:
            return self.db.query(Framework).all()
        except SQLAlchemyError as e:
            raise Exception(f"Database error while fetching all frameworks: {str(e)}")

    def get_framework_by_id(self, framework_id: str) -> Optional[Framework]:
        """Get framework by ID"""
        try:
            return (
                self.db.query(Framework).filter(Framework.id == framework_id).first()
            )
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching framework with id={framework_id}: {str(e)}"
            )

    def get_active_frameworks(self) -> Optional[List[Framework]]:
        """Get all active frameworks"""
        try:
            return self.db.query(Framework).filter(Framework.is_active == True).all()
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching active frameworks: {str(e)}"
            )

    def create_framework(self, framework: Framework) -> Framework:
        """Create a new framework"""
        try:
            self.db.add(framework)
            self.db.commit()
            self.db.refresh(framework)
            return framework
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(f"Database error while creating framework: {str(e)}")
