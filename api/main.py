from fastapi import FastAPI

from api.routes.product import router as product_router

app = FastAPI(
    title="Product Management API",
    description="API for Product Management System",
    version="1.0.0"
)

app.include_router(product_router)


@app.get("/")
def root():
    return {"message": "Product Management API is running"}