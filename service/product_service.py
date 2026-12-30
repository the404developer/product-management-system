from repository.product_repository import ProductRepository
from decimal import Decimal

class ProductService:
    def __init__(self, session):
        self.product_repository = ProductRepository(session)

    def create_product(self, name, image, price, stock):
        product = self.product_repository.create_product(
            name=name,
            image=image,
            price=price,
            stock=stock
        )
        return product

    def read_products(self):
        products = self.product_repository.read_products()
        return products

    def update_product(self, product_id: int, name: str, image: str, price: Decimal, stock: int):
        product = self.product_repository.update_product(product_id, name, image, price, stock)
        return product

    def delete_product(self, product_id: int):
        product = self.product_repository.delete_product(product_id)
        return product
