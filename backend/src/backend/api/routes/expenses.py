from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.get("")
def list_expenses():
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.post("")
def create_expense():
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.get("/{id}")
def get_expense(id: int):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.put("/{id}")
def update_expense(id: int):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.delete("/{id}")
def delete_expense(id: int):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)
