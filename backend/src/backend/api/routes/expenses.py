from fastapi import APIRouter, status

from backend.api.dependencies import CurrentAccount, Database
from backend.api.schemas.errors import ErrorResponse
from backend.api.schemas.expenses import ExpenseInput, ExpenseResponse
from backend.api.services import expenses

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"],
    responses={401: {"model": ErrorResponse, "description": "Missing or invalid account"}},
)

not_found = {404: {"model": ErrorResponse, "description": "Expense not found"}}


@router.get("", response_model=list[ExpenseResponse])
def list_expenses(db: Database, account: CurrentAccount):
    return expenses.get_expenses(db, account)


@router.post("", response_model=ExpenseResponse)
def create_expense(expense: ExpenseInput, db: Database, account: CurrentAccount):
    return expenses.create_expense(db, account, expense)


@router.get("/{id}", response_model=ExpenseResponse, responses=not_found)
def get_expense(id: int, db: Database, account: CurrentAccount):
    return expenses.get_expense_by_id(db, account, id)


@router.put("/{id}", response_model=ExpenseResponse, responses=not_found)
def update_expense(id: int, expense: ExpenseInput, db: Database, account: CurrentAccount):
    return expenses.update_expense(db, account, id, expense)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, responses=not_found)
def delete_expense(id: int, db: Database, account: CurrentAccount):
    return expenses.delete_expense(db, account, id)
