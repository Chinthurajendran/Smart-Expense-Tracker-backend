from sqlmodel import SQLModel, Field, Column,ForeignKey
from datetime import date, datetime
import uuid
import sqlalchemy.dialects.postgresql as pg
from typing import List, Optional


class UserTable(SQLModel, table=True):
    __tablename__ = "usertable"
    user_id: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4
        )
    )
    username: str
    email: str = Field(index=True)
    create_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.utcnow))
    update_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.utcnow))

    def __repr__(self):
        return f"<UserTable {self.username}>"

class CategoriesTable(SQLModel, table=True):
    __tablename__ = "categoriestable"
    categories_id: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4
        )
    )
    categoriesname: str
    create_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.utcnow))
    update_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.utcnow))

def __repr__(self):
    return f"<CategoriesTable {self.categoriesname}>"


class ExpensesTable(SQLModel, table=True):
    __tablename__ = "expensestable"

    expenses_id: uuid.UUID = Field(
        sa_column=Column(pg.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(pg.UUID(as_uuid=True), ForeignKey("usertable.user_id"), nullable=False)
    )
    category_name: str
    description: str
    total_amount: float
    create_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.utcnow))

    def __repr__(self):
        return f"<ExpensesTable {self.expenses_id} - {self.total_amount}>"