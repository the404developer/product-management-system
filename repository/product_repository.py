from decimal import Decimal

from models.product import Product
from  sqlalchemy import select


class ProductRepository:
    def __init__(self, session):
        self.session = session

    def create_product(self, name: str, price: Decimal, stock: int):
        product = Product(
            name=name,
            price=price,
            stock=stock
        )
        self.session.add(product)
        self.session.commit()
        self.session.refresh(product)
        return product

    def read_all_products(self):
        statement = (
            select(Product)
            .where(Product.is_deleted.is_(False))
            .order_by(Product.id)
        )
        products = self.session.execute(statement).scalars().all()

        return products