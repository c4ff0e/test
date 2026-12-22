from datetime import date
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.db.models import Account, Expense

EXPENSES = (
    (1, 1, "2026-11-05", "Acme Plumbing", "1250.00"),
    (2, 1, "2026-11-10", "City Electric", "320.45"),
    (3, 1, "2026-11-15", "GreenLawn Care", "480.00"),
    (4, 2, "2026-11-20", "SafeHome Insurance", "2100.00"),
    (5, 2, "2026-12-01", "City Electric", "298.10"),
)


def seed(session: Session) -> bool:
    if session.scalar(select(Account.id).limit(1)) is not None:
        return False

    session.add_all([
        Account(id=1, name="Oak Street LLC"),
        Account(id=2, name="Riverside Homes LLC"),
    ])
    session.add_all(
        Expense(
            id=expense_id,
            account_id=account_id,
            date=date.fromisoformat(day),
            vendor=vendor,
            amount=Decimal(amount),
        )
        for expense_id, account_id, day, vendor, amount in EXPENSES
    )
    return True


if __name__ == "__main__":
    from backend.db.session import SessionLocal

    with SessionLocal.begin() as session:
        created = seed(session)
    print("Seeded" if created else "Accounts exist, skipping seed.")
