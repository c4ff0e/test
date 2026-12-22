from fastapi import APIRouter

from backend.api.dependencies import Database
from backend.api.schemas.accounts import AccountResponse
from backend.api.services import accounts

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.get("", response_model=list[AccountResponse])
def list_accounts(db: Database):
    return accounts.get_accounts(db)
