# backend/app/schemas/__init__.py
from app.schemas.user import UserSchema, UserRegisterSchema, UserLoginSchema
from app.schemas.subject import SubjectSchema
from app.schemas.goal import GoalSchema
from app.schemas.progress import ProgressSchema

__all__ = [
    'UserSchema', 'UserRegisterSchema', 'UserLoginSchema',
    'SubjectSchema', 'GoalSchema', 'ProgressSchema'
]
