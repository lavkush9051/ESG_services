from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import schemas
from .database import get_db
from .services.question_service import QuestionService
from .services.framework_service import FrameworkService
from .services.disclosure_service import DisclosureService

router = APIRouter(prefix="/frameworks", tags=["frameworks"])


# ==================== Framework Endpoints ====================

@router.get("/all", response_model=list[schemas.Framework])
def get_all_frameworks(db: Session = Depends(get_db)):
    """Get all frameworks"""
    try:
        service = FrameworkService(db)
        return service.get_all_frameworks()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/active", response_model=list[schemas.Framework])
def get_active_frameworks(db: Session = Depends(get_db)):
    """Get all active frameworks"""
    try:
        service = FrameworkService(db)
        return service.get_active_frameworks()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{framework_id}", response_model=schemas.Framework)
def get_framework(framework_id: str, db: Session = Depends(get_db)):
    """Get framework by ID"""
    try:
        service = FrameworkService(db)
        return service.get_framework_by_id(framework_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Questions Endpoints ====================

@router.post("/questions", response_model=schemas.GetQuestionsResponse)
def get_questions(
    request: schemas.GetQuestionsRequest, db: Session = Depends(get_db)
):
    """
    Get all questions for a specific framework and disclosure.
    
    Request expects:
    - framework_id: ID of the framework (string or int)
    - disclosure_id: ID of the disclosure
    
    Returns all questions within that framework and disclosure sorted by sort_order.
    """
    try:
        service = QuestionService(db)
        return service.get_questions_by_framework_and_disclosure(
            str(request.framework_id), request.disclosure_id
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/questions/{question_id}", response_model=schemas.Question)
def get_question(question_id: int, db: Session = Depends(get_db)):
    """Get a specific question by ID"""
    try:
        service = QuestionService(db)
        return service.get_question_by_id(question_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/disclosures/{disclosure_id}/questions", response_model=list[schemas.Question])
def get_questions_by_disclosure(disclosure_id: str, db: Session = Depends(get_db)):
    """Get all questions for a specific disclosure"""
    try:
        service = QuestionService(db)
        return service.get_questions_by_disclosure(disclosure_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Disclosure Endpoints ====================

@router.get("/{framework_id}/disclosures", response_model=list[schemas.Disclosure])
def get_disclosures_by_framework(
    framework_id: str, db: Session = Depends(get_db)
):
    """Get all disclosures for a specific framework"""
    try:
        service = DisclosureService(db)
        return service.get_disclosures_by_framework(framework_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/disclosure/{disclosure_id}", response_model=schemas.Disclosure)
def get_disclosure(disclosure_id: str, db: Session = Depends(get_db)):
    """Get a specific disclosure by ID"""
    try:
        service = DisclosureService(db)
        return service.get_disclosure_by_id(disclosure_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

