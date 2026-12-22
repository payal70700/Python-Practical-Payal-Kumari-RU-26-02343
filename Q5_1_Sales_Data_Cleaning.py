# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Clothing", "Shirt", 2, 800],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 1, 1200],
    [1004, "2026-01-05", "West", "Home", "Lamp", 4, 600],
    [1005, "2026-01-06", "North", "Clothing", "Jeans", np.nan, 1500],
    [1006, "2026-01-07", "South", "Home", "Bottle", 5, np.nan],
    [1007, "2026-01-08", "East", "Electronics", "Mouse", 2, 500],
    [1008, "2026-01-09", "West", "Clothing", "Shirt", 3, 800],
    [1009, "2026-01-10", "North", "Home", "Lamp", 2, 600],
    [1010, "2026-01-11", "South", "Electronics", "Keyboard", 2, 1200],
    [1011, "2026-01-12", "East", "Clothing", "Jeans", 1, 1500],
    [1012, "2026-01-13", "West", "Home", "Bottle", 4, 300],
    [1013, "2026-01-14", "North", "Electronics", "Mouse", 3, 500],
    [1014, "2026-01-15", "South", "Clothing", "Shirt", 2, 800],
    [1015, "2026-01-16", "East", "Home", "Lamp", 1, 600],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicate rows

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic and aligned index calculation
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units.mul(prices)

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nLOC example (first 5 rows):\n", df.loc[:4, ["Order_ID", "Total_Sales"]])
print("\nILOC example (first 5 rows):\n", df.iloc[:5, :3])
print("\nGrouped by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all").to_string())
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
