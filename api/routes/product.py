from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from db.db import SessionLocal
from service.product_service import ProductService
from sqlalchemy.exc import IntegrityError

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=700)
    image: str | None = Field(default=None, max_length=1000)
    price: Decimal = Field(ge=0)
    stock: int = Field(ge=0)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_product(product_data: ProductCreate, db: Session = Depends(get_db)):
    try:
        service = ProductService(db)

        product = service.create_product(
            name=product_data.name,
            image=product_data.image,
            price=product_data.price,
            stock=product_data.stock
        )

        return {
            "id": product.id,
            "name": product.name,
            "image": product.image,
            "price": product.price,
            "stock": product.stock
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="محصولی با این نام قبلاً ثبت شده است."
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="خطای داخلی سرور هنگام ثبت محصول."
        )


@router.get("/")
def read_products(db: Session = Depends(get_db)):
    service = ProductService(db)

    products = service.read_products()

    return [
        {
            "id": product.id,
            "name": product.name,
            "image": product.image,
            "price": product.price,
            "stock": product.stock,
            "is_deleted": product.is_deleted
        }
        for product in products
    ]


@router.put("/{product_id}")
def update_product(
    product_id: int,
    product_data: ProductCreate,
    db: Session = Depends(get_db)
):
    try:
        service = ProductService(db)

        product = service.update_product(
            product_id,
            product_data.name,
            product_data.image,
            product_data.price,
            product_data.stock
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="محصولی با این نام قبلاً ثبت شده است."
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="خطای داخلی سرور هنگام ویرایش محصول."
        )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="محصول یافت نشد."
        )

    return {
        "id": product.id,
        "name": product.name,
        "image": product.image,
        "price": product.price,
        "stock": product.stock
    }


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    try:
        service = ProductService(db)

        product = service.delete_product(product_id)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="خطای داخلی سرور هنگام حذف محصول."
        )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="محصول یافت نشد."
        )

    return {"message": "محصول با موفقیت حذف شد."}