from sqlalchemy.orm import Session
from app.domains.frameworks.repo.disclosure_repo import DisclosureRepo
from app.domains.frameworks.repo.framework_repo import FrameworkRepo
from app.domains.frameworks import schemas


class DisclosureService:
    def __init__(self, db: Session):
        self.db = db
        self.disclosure_repo = DisclosureRepo(db)
        self.framework_repo = FrameworkRepo(db)

    def get_disclosure_by_id(self, disclosure_id: str) -> schemas.Disclosure:
        """Get a specific disclosure by ID"""
        disclosure = self.disclosure_repo.get_disclosure_by_id(disclosure_id)
        if not disclosure:
            raise ValueError(f"Disclosure with id {disclosure_id} not found")

        return schemas.Disclosure.model_validate(disclosure)

    def get_disclosures_by_framework(
        self, framework_id: str
    ) -> list[schemas.Disclosure]:
        """Get all disclosures for a specific framework"""
        framework = self.framework_repo.get_framework_by_id(framework_id)
        if not framework:
            raise ValueError(f"Framework with id {framework_id} not found")

        disclosures = self.disclosure_repo.get_disclosures_by_framework(framework_id)
        return [schemas.Disclosure.model_validate(d) for d in (disclosures or [])]