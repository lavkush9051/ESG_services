from app.domains.frameworks.models import Question, Disclosure, Framework
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError


class QuestionRepo:
    def __init__(self, db: Session):
        self.db = db

    def get_questions_by_framework_and_disclosure(
        self, framework_id: str, disclosure_id: str
    ) -> Optional[List[Question]]:
        """Get all questions for a specific framework and disclosure"""
        try:
            # Join Disclosure with Question and filter by framework_id and disclosure_id
            questions = (
                self.db.query(Question)
                .join(Disclosure, Question.disclosure_id == Disclosure.id)
                .filter(
                    Disclosure.framework_id == framework_id,
                    Disclosure.id == disclosure_id,
                )
                .order_by(Question.sort_order)
                .all()
            )
            return questions
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching questions for framework_id={framework_id}, disclosure_id={disclosure_id}: {str(e)}"
            )

    def get_question_by_id(self, question_id: int) -> Optional[Question]:
        """Get a single question by ID"""
        try:
            return self.db.query(Question).filter(Question.id == question_id).first()
        except SQLAlchemyError as e:
            raise Exception(f"Database error while fetching question with id={question_id}: {str(e)}")

    def get_questions_by_disclosure(self, disclosure_id: str) -> Optional[List[Question]]:
        """Get all questions for a specific disclosure"""
        try:
            return (
                self.db.query(Question)
                .filter(Question.disclosure_id == disclosure_id)
                .order_by(Question.sort_order)
                .all()
            )
        except SQLAlchemyError as e:
            raise Exception(
                f"Database error while fetching questions for disclosure_id={disclosure_id}: {str(e)}"
            )

    def create_question(self, question: Question) -> Question:
        """Create a new question"""
        try:
            self.db.add(question)
            self.db.commit()
            self.db.refresh(question)
            return question
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(f"Database error while creating question: {str(e)}")
