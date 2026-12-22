from sqlalchemy.orm import Session

from backend.api.repo import accounts
from backend.db.models import Account


def get_accounts(db: Session) -> list[Account]:
    return accounts.get_accounts(db)
