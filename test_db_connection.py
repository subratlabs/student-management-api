from sqlalchemy import text

from app.database import engine


try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE()")
        )

        database_name = result.scalar_one()

        print("Database connection successful!")
        print(f"Connected database: {database_name}")

except Exception as error:
    print("Database connection failed!")
    print(error)