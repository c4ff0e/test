from fastapi import APIRouter, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from backend.api.dependencies import Database
from backend.api.schemas.errors import ErrorResponse

router = APIRouter(tags=["Health"])


@router.get("/health", responses={503: {"model": ErrorResponse}})
def health(db: Database) -> dict[str, str]:
    try:
        db.scalar(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "Database unavailable") from exc

    return {"status": "ok"}
