from sqlalchemy import create_engine, text

from db.db import engine
from models.base.base_model import BaseModel
from models.product import Product


def init_database():
    database_name = engine.url.database

    root_url = engine.url.set(database="mysql")

    root_engine = create_engine(root_url)

    with root_engine.connect() as connection:
        connection.execute(
            text(f"CREATE DATABASE IF NOT EXISTS `{database_name}`")
        )

    root_engine.dispose()

    BaseModel.metadata.create_all(engine)

    print("Database initialized successfully")


if __name__ == "__main__":
    init_database()