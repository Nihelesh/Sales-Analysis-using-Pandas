import pandas as pd

# -------------------------------
# Step 1: Create the Dataset
# -------------------------------
orders = pd.DataFrame({
    "OrderID": [101, 102, 103, 104, 105, 106],
    "Customer": ["Rahul", "Anita", "Rahul", "Kiran", "Anita", "Meena"],
    "OrderDate": [
        "2024-01-10", "2024-01-15", "2024-02-05",
        "2024-02-20", "2024-03-01", "2024-03-10"
    ],
    "Amount": [2500, 1800, 3000, None, 2200, 2700],
    "Category": [
        "Electronics", "Clothing", "Electronics",
        "Clothing", "Electronics", "Furniture"
    ]
})

print("Initial Dataset:")
print(orders)
print("\n")

# -------------------------------
# Step 2: Data Cleaning
# -------------------------------
# Convert OrderDate to DateTime
orders["OrderDate"] = pd.to_datetime(orders["OrderDate"])

# Handle missing values
orders["Amount"] = orders["Amount"].fillna(orders["Amount"].median())

print("After Data Cleaning:")
print(orders)
print("\n")

# -------------------------------
# Step 3: Basic Inspection
# -------------------------------
print("Dataset Info:")
print(orders.info())
print("\n")

print("Statistical Summary:")
print(orders.describe())
print("\n")

# -------------------------------
# Step 4: DateTime Feature Engineering
# -------------------------------
orders["Year"] = orders["OrderDate"].dt.year
orders["Month"] = orders["OrderDate"].dt.month_name()

print("After DateTime Feature Engineering:")
print(orders)
print("\n")

# -------------------------------
# Step 5: Filtering
# -------------------------------
high_value_orders = orders[orders["Amount"] > 2500]

print("High Value Orders (Amount > 2500):")
print(high_value_orders)
print("\n")

# -------------------------------
# Step 6: GroupBy Analysis
# -------------------------------
# Total sales per customer
customer_sales = orders.groupby("Customer")["Amount"].sum().reset_index()

print("Total Sales per Customer:")
print(customer_sales)
print("\n")

# Average order value per category
category_avg_sales = orders.groupby("Category")["Amount"].mean().reset_index()

print("Average Order Value per Category:")
print(category_avg_sales)
print("\n")

# -------------------------------
# Step 7: Monthly Sales Analysis
# -------------------------------
monthly_sales = orders.groupby("Month")["Amount"].sum().reset_index()

print("Monthly Total Sales:")
print(monthly_sales)
print("\n")

# -------------------------------
# Step 8: Top Customer
# -------------------------------
top_customer = (
    orders.groupby("Customer")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(1)
)

print("Top Customer by Total Spending:")
print(top_customer)
print("\n")

print("✅ Analysis Completed Successfully")
