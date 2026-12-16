import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass
username = "postgres"
password = getpass("Enter your PostgreSQL password: ")
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database="student_database"
)
engine = create_engine(connection_url)
print("Connecting to PostgreSQL...")
file_path = "data/processed/cleaned_students.csv"
students = pd.read_csv(file_path)
students.to_sql(
    name="students",
    con=engine,
    if_exists="replace",
    index=False
)
print("Data loaded successfully!")
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM students"
    )
    print("Total records inserted:", result.scalar())
engine.dispose()
