import pandas as pd
import matplotlib.pyplot as plt

#STEP 1: Load and Inspect
messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales": ["150", "200", "175", "300", "200",
              "180", "250", "abc", "100", "-50"],
    "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
             "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region": ["North", "South", "north", "East", "South",
               "West", "east", "North", "South", "West"],
})

df = pd.DataFrame(messy)

print("===RAW DATA===")
print(df)
print(f"\nShape: {df.shape}")
print(f"\nMissing values: \n{df.isnull().sum()}")

#STEP 2: Clean it

# Fix Title Case in Products
df["product"] = df["product"].str.strip().str.title()

# Fix Title Case in Region
df["region"] = df["region"].str.strip().str.title()

# Convert Sales to Numeric
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# Fix Invalid Values
df.loc[df["sales"] < 0, "sales"] = pd.NA

# Handle Missing Values in Sales
df = df.dropna(subset=["sales"])
df["product"] = df["product"].fillna("Unknown")

# Convert Dates
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\\===CLEAN DATA===")
print(df)

#STEP 3: Visualize

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
# Chart 1: Total Sales by Product
product_sales = df.groupby("product")["sales"].sum()
axes[0].bar(product_sales.index, product_sales.values, color="steelblue")
axes[0].set_title("Total Sales By Product")
axes[0].set_ylabel("Total Sales")
axes[0].tick_params(axis="x", rotation=45)
print(product_sales)

# Chart 2: Daily Trend
avg_daily = df.groupby("date")["sales"].mean()
axes[1].plot(avg_daily.index, avg_daily.values, marker="o", color="coral")
axes[1].set_title("Daily Sales Trend")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Average Sales")
axes[1].tick_params(axis="x", rotation=45)

# Chart 3: Distribution
axes[2].hist(df["sales"], bins=5, color="seagreen", edgecolor="black")
axes[2].set_title("Sales Distribution")
axes[2].set_xlabel("Sales")
axes[2].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("sales_visualization.png", dpi=150)
plt.show()





