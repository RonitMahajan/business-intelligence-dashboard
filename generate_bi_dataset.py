import pandas as pd
import random
from datetime import datetime, timedelta

# -------------------------------
# CONFIG
# -------------------------------
NUM_RECORDS = 1000

regions = ["North", "South", "East", "West"]
cities = ["Delhi", "Mumbai", "Chennai", "Kolkata", "Bangalore", "Pune"]
states = ["Delhi", "Maharashtra", "Tamil Nadu", "West Bengal", "Karnataka"]

products = [
    ("Wall Tile", "Ceramic", 450),
    ("Floor Tile", "Vitrified", 700),
    ("Parking Tile", "Outdoor", 600),
    ("Bathroom Tile", "Ceramic", 500),
    ("Kitchen Tile", "Porcelain", 850),
]

# -------------------------------
# CREATE PRODUCT DATA
# -------------------------------
product_data = []

for i, (name, category, price) in enumerate(products, start=1):
    product_data.append([
        i,
        name,
        category,
        price
    ])

product_df = pd.DataFrame(product_data, columns=[
    "Product_ID", "Product_Name", "Category", "Unit_Price"
])

# -------------------------------
# CREATE CUSTOMER DATA
# -------------------------------
customer_data = []

for i in range(1, 51):
    customer_data.append([
        i,
        f"Dealer_{i}",
        random.choice(cities),
        random.choice(states)
    ])

customer_df = pd.DataFrame(customer_data, columns=[
    "Dealer_ID", "Dealer_Name", "City", "State"
])

# -------------------------------
# CREATE SALES DATA
# -------------------------------
sales_data = []

start_date = datetime(2024, 1, 1)

for i in range(1, NUM_RECORDS + 1):

    date = start_date + timedelta(days=random.randint(0, 400))
    invoice_id = f"INV{i:05d}"

    dealer = random.choice(customer_df["Dealer_Name"].tolist())
    region = random.choice(regions)

    product = random.choice(product_df.values.tolist())
    product_name = product[1]
    unit_price = product[3]

    quantity = random.randint(1, 50)
    revenue = quantity * unit_price

    sales_data.append([
        date.date(),
        invoice_id,
        dealer,
        region,
        product_name,
        quantity,
        revenue
    ])

sales_df = pd.DataFrame(sales_data, columns=[
    "Date",
    "Invoice_ID",
    "Dealer",
    "Region",
    "Product",
    "Quantity",
    "Revenue"
])

# -------------------------------
# SAVE FILES
# -------------------------------
product_df.to_csv("product_data.csv", index=False)
customer_df.to_csv("customer_data.csv", index=False)
sales_df.to_csv("sales_data.csv", index=False)

print("Datasets created successfully!")
