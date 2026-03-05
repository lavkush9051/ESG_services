from sqlalchemy.orm import Session
from app.domains.frameworks.repo.framework_repo import FrameworkRepo
from app.domains.frameworks.repo.disclosure_repo import DisclosureRepo
from app.domains.frameworks import schemas


class FrameworkService:
    def __init__(self, db: Session):
        self.db = db
        self.framework_repo = FrameworkRepo(db)
        self.disclosure_repo = DisclosureRepo(db)

    def get_all_frameworks(self) -> list[schemas.Framework]:
        """Get all frameworks"""
        frameworks = self.framework_repo.get_all_frameworks()
        return [schemas.Framework.model_validate(f) for f in (frameworks or [])]

    def get_active_frameworks(self) -> list[schemas.Framework]:
        """Get all active frameworks"""
        frameworks = self.framework_repo.get_active_frameworks()
        return [schemas.Framework.model_validate(f) for f in (frameworks or [])]

    def get_framework_by_id(self, framework_id: str) -> schemas.Framework:
        """Get a specific framework by ID"""
        framework = self.framework_repo.get_framework_by_id(framework_id)
        if not framework:
            raise ValueError(f"Framework with id {framework_id} not found")

        return schemas.Framework.model_validate(framework)

    def get_framework_with_disclosures(
        self, framework_id: str
    ) -> dict:
        """Get framework with all its disclosures"""
        framework = self.framework_repo.get_framework_by_id(framework_id)
        if not framework:
            raise ValueError(f"Framework with id {framework_id} not found")

        disclosures = self.disclosure_repo.get_disclosures_by_framework(framework_id)
        
        return {
            "framework": schemas.Framework.model_validate(framework),
            "disclosures": [
                schemas.Disclosure.model_validate(d) for d in (disclosures or [])
            ],
        }