from pydantic import BaseModel,EmailStr,Field
import uuid
from uuid import UUID
from datetime import datetime


class UserCreate(BaseModel):
    username: str
    email: EmailStr

class CategorieCreate(BaseModel):
    categoriesname: str

class ExpenseCreate(BaseModel):
    user_id: UUID
    category_name: str
    description: str
    total_amount: float

class ExpenseRead(BaseModel):
    expenses_id: UUID
    user_id: UUID
    category_name: str
    description: str
    total_amount: float
    create_at: datetime