from typing import Annotated

from fastapi import Depends, Header, HTTPException, status

from backend.api.dependencies.database import Database
from backend.api.repo import accounts
from backend.db.models import Account


def get_current_account(
    db: Database,
    account_id: Annotated[str | None, Header(alias="X-Account-Id")] = None,
) -> Account:
    if account_id and account_id.isascii() and account_id.isdecimal() and len(account_id) <= 10:
        account = accounts.get_account_by_id(db, int(account_id))
        if account is not None:
            return account

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Missing or invalid account",
    )


CurrentAccount = Annotated[Account, Depends(get_current_account)]
