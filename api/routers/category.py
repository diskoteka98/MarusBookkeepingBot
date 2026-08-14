from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.deps import get_db
from api.schemas import CategoryCreate, CategoryOut
from db.repositories.category import create_category, list_category

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryOut])
def get_categories(session: Session = Depends(get_db)):
    return list_category(session)


@router.post("", response_model=CategoryOut, status_code=201)
def post_category(
    payload: CategoryCreate,
    session: Session = Depends(get_db),
):
    return create_category(session, name=payload.name)
