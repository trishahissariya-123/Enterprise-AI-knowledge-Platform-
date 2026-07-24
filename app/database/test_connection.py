from app.database.database import engine
try:
    with engine.connect() as conn:
        print("Conncted Successfuly")
except Exception as e:
    print(e)        