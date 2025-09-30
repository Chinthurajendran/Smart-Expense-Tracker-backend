from fastapi import APIRouter, HTTPException, Depends, status
from db.models import *
from db.database import get_session
import uuid
from sqlmodel import SQLModel, Session, select, extract
from .schemas import *
from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi.responses import JSONResponse

auth_router = APIRouter()


@auth_router.post("/usercreate", response_model=UserCreate)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_session)):
    result = await session.exec(select(UserTable).where(UserTable.email == user.email))
    existing_user = result.first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = UserTable(username=user.username, email=user.email)
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content={
            "message": "User account has been successfully created."
        }
    )


@auth_router.post("/categorycreate", response_model=CategorieCreate)
async def create_category(categorie: CategorieCreate, session: AsyncSession = Depends(get_session)):
    existing_category = (await session.exec(
        select(CategoriesTable).where(
            CategoriesTable.categoriesname == categorie.categoriesname)
    )).first()

    if existing_category:
        raise HTTPException(status_code=400, detail="Category already exists.")

    new_categorie = CategoriesTable(categoriesname=categorie.categoriesname)
    session.add(new_categorie)
    await session.commit()
    await session.refresh(new_categorie)

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content={
            "message": f"Category '{new_categorie.categoriesname}' has been successfully created."
        }
    )


@auth_router.get("/users")
async def get_all_users(session: AsyncSession = Depends(get_session)):
    result = await session.exec(
        select(UserTable.user_id, UserTable.username)
    )
    users = result.all()

    if not users:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"message": "No users found."}
        )

    formatted_users = [
        {"id": str(usr[0]), "name": usr[1]} for usr in users
    ]

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"users": formatted_users}
    )


@auth_router.get("/categories")
async def get_all_categories(session: AsyncSession = Depends(get_session)):
    result = await session.exec(
        select(CategoriesTable.categories_id, CategoriesTable.categoriesname)
    )
    categories = result.all()

    if not categories:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"message": "No categories found."}
        )
    formatted_categories = [
        {"id": str(cat[0]), "name": cat[1]} for cat in categories
    ]

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"categories": formatted_categories}
    )


@auth_router.post("/addexpense")
async def add_expense(expense: ExpenseCreate, session: AsyncSession = Depends(get_session)):
    user = await session.get(UserTable, expense.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    new_expense = ExpensesTable(
        user_id=expense.user_id,
        category_name=expense.category_name,
        description=expense.description,
        total_amount=expense.total_amount
    )
    session.add(new_expense)
    await session.commit()
    await session.refresh(new_expense)

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content={"message": "Expense added successfully!"}
    )


@auth_router.get("/userexpnece/{user_id}")
async def get_user_expenses(user_id: UUID, session: AsyncSession = Depends(get_session)):
    stmt = select(ExpensesTable).where(ExpensesTable.user_id == user_id)
    result = await session.execute(stmt)
    expenses = result.scalars().all()

    if not expenses:
        raise HTTPException(
            status_code=404, detail="No expenses found for this user")

    formatted_expenses = [
        {
            "expenses_id": str(exp.expenses_id),
            "user_id": str(exp.user_id),
            "category_name": exp.category_name,
            "description": exp.description,
            "total_amount": exp.total_amount,
            "create_at": exp.create_at.strftime("%d-%m-%Y")
        }
        for exp in expenses
    ]

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"expenses": formatted_expenses}
    )


@auth_router.get("/monthlyreport/{user_id}")
async def get_monthly_report(user_id: UUID, year: int, month: int, session: AsyncSession = Depends(get_session)):
    stmt = select(ExpensesTable).where(
        ExpensesTable.user_id == user_id,
        extract("year", ExpensesTable.create_at) == year,
        extract("month", ExpensesTable.create_at) == month
    )
    result = await session.execute(stmt)
    expenses = result.scalars().all()

    if not expenses:
        return JSONResponse(
            status_code=200,
            content={
                "user_id": str(user_id),
                "total_expenses": "0.00",
                "expenses_by_category": []
            }
        )
    total_expenses = sum(exp.total_amount for exp in expenses)

    expenses_by_category = {}
    for exp in expenses:
        expenses_by_category[exp.category_name] = expenses_by_category.get(
            exp.category_name, 0) + exp.total_amount
    formatted_categories = [
        {"category_name": cat, "total_amount": f"{amount:.2f}"}
        for cat, amount in expenses_by_category.items()
    ]

    return JSONResponse(
        status_code=200,
        content={
            "user_id": str(user_id),
            "total_expenses": f"{total_expenses:.2f}",
            "expenses_by_category": formatted_categories
        }
    )
