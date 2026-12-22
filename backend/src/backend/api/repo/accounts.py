from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.db.models import Account


def get_accounts(db: Session) -> list[Account]:
    return list(db.scalars(select(Account).order_by(Account.id)))


def get_account_by_id(db: Session, account_id: int) -> Account | None:
    return db.get(Account, account_id)
