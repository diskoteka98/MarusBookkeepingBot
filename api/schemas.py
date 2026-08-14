from pydantic import BaseModel, ConfigDict, Field


class HealthResponse(BaseModel):
    status: str


class ExpenseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    category_id: int
    currency_code: str
    amount: float
    note: str | None
    created_at: str


class ExpenseCreate(BaseModel):
    telegram_id: int
    note: str
    amount: float = Field(gt=0)
    currency_code: str
    category_id: int


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class CategoryCreate(BaseModel):
    name: str = Field(min_length=1)


class CurrencyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    code: str
    symbol: str
    name: str


class CurrencyCreate(BaseModel):
    code: str = Field(min_length=3, max_length=3)
    symbol: str = Field(min_length=1, max_length=1)
    name: str = Field(min_length=1, max_length=3)
