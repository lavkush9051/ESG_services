from app.domains.frameworks.models import Disclosure
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError


class DisclosureRepo:
    def __init__(self, db: Session):
        self.db = db

    def get_disclosure_by_id(self, disclosure_id: str) -> Optional[Disclosure]:
        """Get a specific disclosure by ID"""
        try:
            return (
                self.db.query(Disclosure).filter(Disclosure.id == disclosure_id).first()
            )
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching disclosure with id={disclosure_id}: {str(e)}"
            )

    def get_disclosures_by_framework(
        self, framework_id: str
    ) -> Optional[List[Disclosure]]:
        """Get all disclosures for a specific framework"""
        try:
            return (
                self.db.query(Disclosure)
                .filter(Disclosure.framework_id == framework_id)
                .all()
            )
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching disclosures for framework_id={framework_id}: {str(e)}"
            )

    def create_disclosure(self, disclosure: Disclosure) -> Disclosure:
        """Create a new disclosure"""
        try:
            self.db.add(disclosure)
            self.db.commit()
            self.db.refresh(disclosure)
            return disclosure
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(f"Database error while creating disclosure: {str(e)}")
