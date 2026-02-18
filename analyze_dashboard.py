import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder if not exists
os.makedirs("reports", exist_ok=True)


# -------------------------------
# LOAD DATA
# -------------------------------
sales = pd.read_csv("sales_data.csv")

# -------------------------------
# CLEAN DATA
# -------------------------------
sales["Date"] = pd.to_datetime(sales["Date"])
sales.drop_duplicates(inplace=True)
sales = sales[sales["Revenue"] > 0]

# -------------------------------
# KPIs
# -------------------------------
total_sales = sales["Revenue"].sum()
total_orders = sales["Invoice_ID"].nunique()
total_quantity = sales["Quantity"].sum()
avg_order = total_sales / total_orders

# Save KPIs
with open("reports/kpi_report.txt", "w") as f:
    f.write("BUSINESS INTELLIGENCE KPI REPORT\n\n")
    f.write(f"Total Sales: {round(total_sales,2)}\n")
    f.write(f"Total Orders: {total_orders}\n")
    f.write(f"Total Quantity: {total_quantity}\n")
    f.write(f"Average Order Value: {round(avg_order,2)}\n")

print("KPI report saved.")

# -------------------------------
# MONTHLY SALES
# -------------------------------
sales["Month"] = sales["Date"].dt.to_period("M")
monthly = sales.groupby("Month")["Revenue"].sum()

plt.figure()
monthly.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.savefig("reports/monthly_sales.png")
plt.close()

# -------------------------------
# REGION SALES
# -------------------------------
region = sales.groupby("Region")["Revenue"].sum()

plt.figure()
region.plot(kind="bar")
plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.savefig("reports/region_sales.png")
plt.close()

# -------------------------------
# TOP DEALERS
# -------------------------------
top = sales.groupby("Dealer")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure()
top.plot(kind="bar")
plt.title("Top 10 Dealers")
plt.xlabel("Dealer")
plt.ylabel("Revenue")
plt.savefig("reports/top_dealers.png")
plt.close()

print("Charts saved in reports folder.")
print("Analysis completed successfully.")
