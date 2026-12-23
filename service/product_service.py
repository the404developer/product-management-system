from repository.product_repository import ProductRepository


class ProductService:
    def __init__(self, session):
        self.product_repository = ProductRepository(session)

    def create_product(self, name, price, stock):
        product = self.product_repository.create_product(
            name=name,
            price=price,
            stock=stock
        )
        return product

    def read_all_products(self):
        products = self.product_repository.read_all_products()
        return products
