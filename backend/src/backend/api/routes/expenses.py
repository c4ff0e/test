from fastapi import APIRouter, HTTPException, status

from backend.api.schemas.expenses import ExpenseInput, ExpenseResponse

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.get("", response_model=list[ExpenseResponse])
def list_expenses():
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.post("", response_model=ExpenseResponse)
def create_expense(expense: ExpenseInput):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.get("/{id}", response_model=ExpenseResponse)
def get_expense(id: int):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.put("/{id}", response_model=ExpenseResponse)
def update_expense(id: int, expense: ExpenseInput):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@router.delete("/{id}")
def delete_expense(id: int):
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)
