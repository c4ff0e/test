from datetime import date
from decimal import Decimal

import sqlalchemy as sa
from sqlalchemy.orm import Session

from backend.db.models import Expense


def get_expenses(db: Session, account_id: int) -> list[Expense]:
    statement = (
        sa.select(Expense)
        .where(Expense.account_id == account_id)
        .order_by(Expense.date.desc(), Expense.id.desc())
    )
    return list(db.scalars(statement))


def get_expense_by_id(db: Session, account_id: int, expense_id: int) -> Expense | None:
    statement = sa.select(Expense).where(
        Expense.account_id == account_id, Expense.id == expense_id
    )
    return db.scalar(statement)


def create_expense(
    db: Session,
    account_id: int,
    *,
    date: date,
    vendor: str,
    amount: Decimal,
    note: str | None = None,
) -> Expense:
    expense = Expense(
        account_id=account_id, date=date, vendor=vendor, amount=amount, note=note
    )
    db.add(expense)
    db.flush()
    return expense


def update_expense(
    db: Session,
    account_id: int,
    expense_id: int,
    *,
    date: date,
    vendor: str,
    amount: Decimal,
    note: str | None = None,
) -> Expense | None:
    statement = (
        sa.update(Expense)
        .where(Expense.account_id == account_id, Expense.id == expense_id)
        .values(date=date, vendor=vendor, amount=amount, note=note)
    )
    db.execute(statement)
    return get_expense_by_id(db, account_id, expense_id)


def delete_expense(db: Session, account_id: int, expense_id: int) -> bool:
    statement = sa.delete(Expense).where(
        Expense.account_id == account_id, Expense.id == expense_id
    )
    return db.execute(statement).rowcount == 1
