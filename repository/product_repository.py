from decimal import Decimal

from models.product import Product
from sqlalchemy import select


class ProductRepository:
    def __init__(self, session):
        self.session = session

    def create_product(self, name: str, image: str, price: Decimal, stock: int):
        product = Product(
            name=name,
            image=image,
            price=price,
            stock=stock
        )
        self.session.add(product)
        self.session.commit()
        self.session.refresh(product)
        return product

    def read_products(self):
        statement = (
            select(Product)
            .where(Product.is_deleted.is_(False))
            .order_by(Product.id)
        )
        products = self.session.execute(statement).scalars().all()

        return products

    def update_product(self, product_id: int, name: str, image: str, price: Decimal, stock: int):
        product = self.session.get(Product, product_id)
        if product is None or product.is_deleted:
            return None

        product.name = name
        product.image = image
        product.price = price
        product.stock = stock

        self.session.commit()
        self.session.refresh(product)

        return product

    def delete_product(self, product_id: int):
        product = self.session.get(Product, product_id)

        if product is None or product.is_deleted:
            return None

        product.is_deleted = True
        suffix = f"__deleted_{product.id}"
        product.name = product.name[:700 - len(suffix)] + suffix

        self.session.commit()
        self.session.refresh(product)

        return product
