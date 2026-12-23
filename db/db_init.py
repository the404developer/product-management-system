from models.base.base_model import BaseModel
from db.db import engine
from models.product import Product
from models.user import User


if __name__ == "__main__":
    BaseModel.metadata.create_all(engine)
    print("Database created successfully")
