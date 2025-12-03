import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
from datetime import datetime
import json

# Set style for better visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

print("=" * 80)
print("PHASE 2: DATA CLEANING AND DEEP ANALYSIS")
print("=" * 80)

# Load the dataset
df = pd.read_csv('sales_data.csv')

print("\n1. CHECKING FOR MISSING VALUES:")
missing_values = df.isnull().sum()
print(missing_values)
print(f"   Total missing values: {missing_values.sum()}")

print("\n2. CHECKING FOR DUPLICATES:")
duplicates = df.duplicated().sum()
print(f"   Number of duplicate rows: {duplicates}")

print("\n3. DATA STANDARDIZATION:")
# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])
print(f"   ✓ Date column converted to datetime format")

# Standardize text columns
df['Product'] = df['Product'].str.strip()
df['Category'] = df['Category'].str.strip()
df['Country'] = df['Country'].str.strip()
print(f"   ✓ Text columns standardized (whitespace removed)")

print("\n4. CALCULATING TOTAL REVENUE PER ORDER:")
df['Total_Revenue'] = df['Price'] * df['Quantity']
print(df[['OrderID', 'Product', 'Price', 'Quantity', 'Total_Revenue']].to_string())

print("\n5. CATEGORY ANALYSIS:")
category_sales = df.groupby('Category').agg({
    'Total_Revenue': 'sum',
    'Quantity': 'sum',
    'OrderID': 'count'
}).round(2)
category_sales.columns = ['Total_Revenue', 'Total_Quantity', 'Order_Count']
category_sales = category_sales.sort_values('Total_Revenue', ascending=False)
print(category_sales)
most_sold_category = category_sales['Total_Revenue'].idxmax()
print(f"\n   → Most Sold Category (by revenue): {most_sold_category}")

print("\n6. PRODUCT ANALYSIS:")
product_sales = df.groupby('Product').agg({
    'Total_Revenue': 'sum',
    'Quantity': 'sum'
}).round(2)
product_sales = product_sales.sort_values('Total_Revenue', ascending=False)
print(product_sales)
best_selling_product = product_sales['Total_Revenue'].idxmax()
print(f"\n   → Best Selling Product (by revenue): {best_selling_product}")

print("\n7. CUSTOMER AGE ANALYSIS:")
avg_age = df['Customer_Age'].mean()
median_age = df['Customer_Age'].median()
min_age = df['Customer_Age'].min()
max_age = df['Customer_Age'].max()
print(f"   Average Customer Age: {avg_age:.2f} years")
print(f"   Median Customer Age: {median_age:.2f} years")
print(f"   Age Range: {min_age} - {max_age} years")

print("\n8. COUNTRY ANALYSIS:")
country_sales = df.groupby('Country').agg({
    'Total_Revenue': 'sum',
    'OrderID': 'count'
}).round(2)
country_sales.columns = ['Total_Revenue', 'Order_Count']
country_sales = country_sales.sort_values('Total_Revenue', ascending=False)
print(country_sales)

print("\n9. TIME-BASED ANALYSIS:")
df['Day'] = df['Date'].dt.day
daily_sales = df.groupby('Date').agg({
    'Total_Revenue': 'sum',
    'OrderID': 'count'
}).round(2)
daily_sales.columns = ['Total_Revenue', 'Order_Count']
print(daily_sales)

print("\n10. DETECTING UNUSUAL VALUES:")
print("\n   Price Analysis:")
price_stats = df['Price'].describe()
print(f"   - Lowest Price: ${price_stats['min']:.2f} (Socks)")
print(f"   - Highest Price: ${price_stats['max']:.2f} (Monitor)")
print(f"   - Price Range: ${price_stats['max'] - price_stats['min']:.2f}")

print("\n   Quantity Analysis:")
quantity_stats = df['Quantity'].describe()
print(f"   - Lowest Quantity: {int(quantity_stats['min'])}")
print(f"   - Highest Quantity: {int(quantity_stats['max'])} (Socks)")
print(f"   - Average Quantity: {quantity_stats['mean']:.2f}")

print("\n11. OVERALL METRICS:")
total_revenue = df['Total_Revenue'].sum()
total_orders = len(df)
avg_order_value = total_revenue / total_orders
print(f"   Total Revenue: ${total_revenue:.2f}")
print(f"   Total Orders: {total_orders}")
print(f"   Average Order Value: ${avg_order_value:.2f}")

# Save comprehensive analysis
analysis_results = {
    "data_quality": {
        "missing_values": int(missing_values.sum()),
        "duplicates": int(duplicates),
        "total_records": len(df)
    },
    "revenue_metrics": {
        "total_revenue": float(total_revenue),
        "average_order_value": float(avg_order_value),
        "total_orders": int(total_orders)
    },
    "category_analysis": {
        "most_sold_category": most_sold_category,
        "category_breakdown": category_sales.to_dict()
    },
    "product_analysis": {
        "best_selling_product": best_selling_product,
        "product_breakdown": product_sales.to_dict()
    },
    "customer_analysis": {
        "average_age": float(avg_age),
        "median_age": float(median_age),
        "age_range": [int(min_age), int(max_age)]
    },
    "country_analysis": country_sales.to_dict(),
    "unusual_findings": {
        "highest_price_product": "Monitor ($159.99)",
        "lowest_price_product": "Socks ($5.99)",
        "highest_quantity_order": "Socks (5 units)"
    }
}

with open('analysis_phase2.json', 'w') as f:
    json.dump(analysis_results, f, indent=2)

# Save cleaned dataset
df.to_csv('sales_data_cleaned.csv', index=False)

print("\n✓ Phase 2 complete - Deep analysis saved to analysis_phase2.json")
print("✓ Cleaned dataset saved to sales_data_cleaned.csv")
