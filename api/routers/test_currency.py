from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.deps import get_db
from api.schemas import CurrencyOut, CurrencyCreate
from db.repositories.currency import list_currencies, create_currency

router = APIRouter(prefix="/test/currencies", tags=["test"])


@router.get("", response_model=list[CurrencyOut])
def test_currency(session: Session = Depends(get_db)):
    return list_currencies(session)


@router.post("", response_model=CurrencyOut, status_code=201)
def post_currency(
    payload: CurrencyCreate,
    session: Session = Depends(get_db),
):
    return create_currency(
        session, code=payload.code, symbol=payload.symbol, name=payload.name
    )
