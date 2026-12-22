from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from backend.api.repo import expenses
from backend.api.schemas.expenses import ExpenseInput
from backend.db.models import Account, Expense


def get_expenses(db: Session, account: Account) -> list[Expense]:
    return expenses.get_expenses(db, account.id)


def get_expense_by_id(db: Session, account: Account, expense_id: int) -> Expense:
    expense = expenses.get_expense_by_id(db, account.id, expense_id)
    if expense is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Expense not found")
    return expense


def create_expense(db: Session, account: Account, data: ExpenseInput) -> Expense:
    expense = expenses.create_expense(db, account.id, **data.model_dump())
    db.commit()
    return expense


def update_expense(
    db: Session, account: Account, expense_id: int, data: ExpenseInput
) -> Expense:
    expense = expenses.update_expense(db, account.id, expense_id, **data.model_dump())
    if expense is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Expense not found")
    db.commit()
    return expense


def delete_expense(db: Session, account: Account, expense_id: int) -> None:
    if not expenses.delete_expense(db, account.id, expense_id):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Expense not found")
    db.commit()
