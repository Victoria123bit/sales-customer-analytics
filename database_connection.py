import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True
)

query = """
SELECT
    o.OrderID,
    o.OrderDate,
    c.CustomerName,
    c.Region,
    p.ProductName,
    p.UnitPrice,
    o.Quantity,
    (p.UnitPrice * o.Quantity) AS Revenue
FROM Orders AS o
INNER JOIN Customers AS c
    ON o.CustomerID = c.CustomerID
INNER JOIN Products AS p
    ON o.ProductID = p.ProductID
ORDER BY o.OrderDate, o.OrderID;
"""

if __name__ == "__main__":
    with engine.connect() as connection:
        df = pd.read_sql(text(query), connection)

    print("\n=== MYSQL CONNECTION SUCCESSFUL ===")
    print("\nFirst five records:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nTotal revenue:")
    print(f"₦{df['Revenue'].sum():,.2f}")

    print("\nTotal orders:")
    print(df["OrderID"].nunique())