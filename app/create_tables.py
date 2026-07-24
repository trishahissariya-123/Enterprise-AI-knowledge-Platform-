from app.database.database import engine
from app.database.base import Base
print("Creating tables.....")
Base.metadata.create_all(bind=engine)
print("Tables created succesfully")
