from fastapi import FastAPI

from contextlib import asynccontextmanager
from bot_service import initialize_storage

from api.routers.health import router as health_router
from api.routers.expenses import router as expenses_router
from api.routers.category import router as category_router
from api.routers.test_currency import router as test_currency_router
from api.routers.telegram import router as telegram_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_storage()
    yield


app = FastAPI(title="MarusBookkeepingBot API", lifespan=lifespan)
app.include_router(health_router)
app.include_router(expenses_router)
app.include_router(category_router)
app.include_router(test_currency_router)
app.include_router(telegram_router)
