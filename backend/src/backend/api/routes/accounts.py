from fastapi import APIRouter, HTTPException, status

from backend.api.schemas.accounts import AccountResponse

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.get("", response_model=list[AccountResponse])
def list_accounts():
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)
