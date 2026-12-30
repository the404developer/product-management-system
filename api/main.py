from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.routes.product import router as product_router
from db.db_init import init_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_database()
    yield


app = FastAPI(
    title="Product Management API",
    description="API for Product Management System",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(product_router)


@app.get("/")
def root():
    return {"message": "Product Management API is running"}