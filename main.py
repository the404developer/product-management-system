from db.db import SessionLocal
from service.product_service import ProductService

with SessionLocal() as session:
    product_service = ProductService(session)

    products = product_service.read_all_products()
    for product in products:
        print(product)


