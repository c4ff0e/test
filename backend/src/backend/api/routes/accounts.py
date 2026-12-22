from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.get("")
def list_accounts():
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)
