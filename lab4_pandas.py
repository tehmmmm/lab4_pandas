"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
# 1a. Read sales.csv into a DataFrame called df. Print the first 5 rows.

import pandas as pd

df = pd.read_csv("sales.csv")
print(df.head())

# 1b. Print the shape and the list of column names.

print(df.shape)
print(df.columns.tolist())

# 1c. Print describe(), rounded to 1 decimal.

print(df.describe().round(1))

# 1d. Print how many DIFFERENT products there are. Hint: .nunique()

print(df["product"].nunique())


# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")
# 2a. Print only the product and qty columns, first 3 rows.

print(df[["product", "qty"]].head(3))

# 2b. Print the city of the row with label 3 (use loc).

print(df.loc[3, "city"])

# 2c. Print all orders from Lahore.

print(df[df["city"] == "Lahore"])

# 2d. Print product, city and price of Electronics orders with
#     price above 1000. Hint: two conditions, & and brackets.

print(df[(df["product"] == "Electronics") & (df["price"] > 1000)][["product", "city", "price"]])

# 2e. Print the 3 orders with the largest qty (product and qty only).

print(df.nlargest(3, "qty")[["product", "qty"]])


# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")
# 3a. Add a column "revenue" = qty * price. Print the total revenue.

df["revenue"] = df["qty"] * df["price"]
print(df["revenue"].sum())

# 3b. Print total revenue for each category.

print(df.groupby("category")["revenue"].sum())

# 3c. Print total revenue for each city, largest first.

print(df.groupby("city")["revenue"].sum().sort_values(ascending=False))
# 3d. Print the top 3 products by total qty sold.

print(df.groupby("product")["qty"].sum().sort_values(ascending=False).head(3))

# 3e. Print the order_id, product and revenue of the biggest order.
#     Hint: idxmax() gives the row label; use it with loc.

biggest = df["revenue"].idxmax()
print(df.loc[biggest, ["order_id", "product", "revenue"]])

# 3f. Add a column "size": "Big" if revenue is 3000 or more, else "Small".
#     Print how many Big and Small orders there are.

df["size"] = ["Big" if x >= 3000 else "Small" for x in df["revenue"]]
print(df["size"].value_counts())

# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")
# 4a. Read sales_messy.csv into m. Print how many values are missing
#     in each column.

m = pd.read_csv("sales_messy.csv")
print(m.isna().sum())

# 4b. Remove duplicate rows.

m = m.drop_duplicates()

# 4c. Fix the city names: remove extra spaces and use Title Case.
#     Hint: .str.strip().str.title()

m["city"] = m["city"].str.strip().str.title()


# 4d. Convert qty to numbers; anything that is not a number becomes NaN.

m["qty"] = pd.to_numeric(m["qty"], errors='coerce')

# 4e. Fill missing prices with the MEDIAN price.

m["price"] = pd.to_numeric(m["price"], errors='coerce')
m["price"] = m["price"].fillna(m["price"].median())

# 4f. Drop rows that still have missing values. Print m and its shape.

m = m.dropna()
print(m)
print(m.shape)

# 4g. Save the result as sales_clean.csv without the index.

m.to_csv("sales_clean.csv", index=False)