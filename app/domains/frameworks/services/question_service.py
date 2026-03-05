
from sqlalchemy.orm import Session
from app.domains.frameworks.repo.question_repo import QuestionRepo
from app.domains.frameworks.repo.disclosure_repo import DisclosureRepo
from app.domains.frameworks.repo.framework_repo import FrameworkRepo
from app.domains.frameworks import schemas


class QuestionService:
    def __init__(self, db: Session):
        self.db = db
        self.question_repo = QuestionRepo(db)
        self.disclosure_repo = DisclosureRepo(db)
        self.framework_repo = FrameworkRepo(db)

    def get_questions_by_framework_and_disclosure(
        self, framework_id: str, disclosure_id: str
    ) -> schemas.GetQuestionsResponse:
        """
        Get all questions for a specific framework and disclosure.
        Validates that the framework and disclosure exist before returning questions.
        """
        # Verify framework exists
        framework = self.framework_repo.get_framework_by_id(framework_id)
        if not framework:
            raise ValueError(f"Framework with id {framework_id} not found")

        # Verify disclosure exists and belongs to the framework
        disclosure = self.disclosure_repo.get_disclosure_by_id(disclosure_id)
        if not disclosure:
            raise ValueError(f"Disclosure with id {disclosure_id} not found")

        if disclosure.framework_id != framework_id:
            raise ValueError(
                f"Disclosure {disclosure_id} does not belong to framework {framework_id}"
            )

        # Get all questions
        questions = (
            self.question_repo.get_questions_by_framework_and_disclosure(
                framework_id, disclosure_id
            )
        )

        # Convert to schema response
        return schemas.GetQuestionsResponse(
            framework_id=framework_id,
            disclosure_id=disclosure_id,
            questions=[
                schemas.Question.model_validate(q) for q in (questions or [])
            ],
            total=len(questions) if questions else 0,
        )

    def get_questions_by_disclosure(
        self, disclosure_id: str
    ) -> list[schemas.Question]:
        """Get all questions for a specific disclosure"""
        disclosure = self.disclosure_repo.get_disclosure_by_id(disclosure_id)
        if not disclosure:
            raise ValueError(f"Disclosure with id {disclosure_id} not found")

        questions = self.question_repo.get_questions_by_disclosure(disclosure_id)
        return [schemas.Question.model_validate(q) for q in (questions or [])]

    def get_question_by_id(self, question_id: int) -> schemas.Question:
        """Get a single question by ID"""
        question = self.question_repo.get_question_by_id(question_id)
        if not question:
            raise ValueError(f"Question with id {question_id} not found")

        return schemas.Question.model_validate(question)