from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from db.db import SessionLocal
from service.product_service import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=700)
    price: Decimal = Field(ge=0)
    stock: int = Field(ge=0)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_product(
    product_data: ProductCreate,
    db: Session = Depends(get_db)
):
    try:
        service = ProductService(db)

        product = service.create_product(
            name=product_data.name,
            price=product_data.price,
            stock=product_data.stock
        )

        return {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock
        }

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.get("/")
def read_all_products(db: Session = Depends(get_db)):
    service = ProductService(db)

    products = service.read_all_products()

    return [
        {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "is_deleted": product.is_deleted
        }
        for product in products
    ]