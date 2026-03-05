from pydantic import BaseModel
from typing import List, Optional, Union, Any
from datetime import datetime


# Framework Schemas
class FrameworkBase(BaseModel):
    title: str
    version: str
    description: str
    is_active: bool


class FrameworkCreate(FrameworkBase):
    pass


class Framework(FrameworkBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Disclosure Schemas
class DisclosureBase(BaseModel):
    framework_id: str
    code: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    metadata_value: Optional[str] = None


class DisclosureCreate(DisclosureBase):
    pass


class Disclosure(DisclosureBase):
    id: str

    class Config:
        from_attributes = True


# Question Schemas
class QuestionBase(BaseModel):
    disclosure_id: str
    text: Optional[str] = None
    input_type: Optional[str] = None
    unit: Optional[str] = None
    validation_rules: Optional[Any] = None
    sort_order: int


class QuestionCreate(QuestionBase):
    pass


class Question(QuestionBase):
    id: int

    class Config:
        from_attributes = True


# Request/Response Schemas for get questions endpoint
class GetQuestionsRequest(BaseModel):
    framework_id: Union[int, str]
    disclosure_id: str


class GetQuestionsResponse(BaseModel):
    framework_id: Union[int, str]
    disclosure_id: str
    questions: List[Question]
    total: int

    class Config:
        from_attributes = True
