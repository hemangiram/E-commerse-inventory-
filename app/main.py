from fastapi import FastAPI
from app.api.inventory import router as inventory_router
from app.api.order import router as order_router
from app.api.analytics import router as analytics_router
from app.api.csv_import import router as csv_router
from app.api.auth import router as auth_router

from app.database.database import create_engine


app = FastAPI(
    title = "E-commerce & Inventory Api"
)


app.include_router(inventory_router)
app.include_router(order_router)
app.include_router(analytics_router)
app.include_router(csv_router)
app.include_router(auth_router)




@app.get("/")
def root():
    return "hello"