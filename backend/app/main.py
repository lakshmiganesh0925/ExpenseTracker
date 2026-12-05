
from fastapi import FastAPI
from sqlalchemy import text
from app.routes.expenses import router as expenses_router
from app.database import engine
from app.core.config import settings
from app.routes.auth import router as auth_router
from app.routes.groups import router as groups_router
from app.routes.splits import router as splits_router
from app.routes.balances import router as balances_router
from app.routes.settlements import router as settlements_router


app = FastAPI(
    title=settings.APP_NAME,
    description="Expense Sharing Application API",
    version="1.0.0"
)




app.include_router(splits_router)
app.include_router(auth_router)
app.include_router(groups_router)
app.include_router(expenses_router)
app.include_router(balances_router)
app.include_router(settlements_router)

@app.get("/")
def root():

    return {
        "message": "Welcome to Expense Sharing Application",
        "status": "running"
    }


@app.get("/health")
def health():

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "disconnected"
        }
