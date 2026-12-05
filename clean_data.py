import pandas as pd
df = pd.read_csv("shop_sales_messy.csv")

df = df.drop_duplicates()

df['unit_price'] = df['unit_price'].fillna(df['unit_price'].median())
df['customer_name'] = df['customer_name'].fillna('Unknown')
df['city'] = df['city'].fillna('Unknown')

df['unit_price'] = df['unit_price'].abs()
df = df[df['quantity'] != 0]

df.to_csv("my_clean_data.csv", index=False)

print("Data cleaning complete!")
print(f"final row count : {len(df)}")
