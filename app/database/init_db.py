from app.database.database import engine, Base
# Import models so SQLAlchemy knows about them
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.models.user import User


Base.metadata.create_all(bind=engine)


print("Tables created successfully.")


