import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("my_clean_data.csv")
engine = create_engine(
    "postgresql://ayeshaferdausdrishty@localhost:5432/ayeshaferdausdrishty")

df.to_sql("shop_sales", engine, if_exists="replace", index=False)

check = pd.read_sql("SELECT COUNT(*) FROM shop_sales", engine)
print("Data loaded to PostgreSQL successfully!")
print(check)
