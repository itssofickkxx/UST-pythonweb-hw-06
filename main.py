from database import engine
from models.base import Base
from models.db_models import *   # важливо: підтягує всі моделі


def create_tables():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    create_tables()
    print("Tables created")