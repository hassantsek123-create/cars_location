import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os

# Set style
sns.set_style('whitegrid')
sns.set_palette("husl")

# Load cleaned data
df = pd.read_csv('sales_data_cleaned.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Total_Revenue'] = df['Price'] * df['Quantity']

print("=" * 80)
print("PHASE 3: CREATING VISUALIZATIONS")
print("=" * 80)

# Create directory for images
os.makedirs('charts', exist_ok=True)

# 1. Sales per Category - Bar Chart
print("\n1. Creating Bar Chart: Sales per Category...")
plt.figure(figsize=(10, 6))
category_revenue = df.groupby('Category')['Total_Revenue'].sum().sort_values(ascending=False)
colors_cat = ['#FF6B6B', '#4ECDC4', '#45B7D1']
bars = plt.bar(category_revenue.index, category_revenue.values, color=colors_cat, edgecolor='black', linewidth=1.5)
plt.title('Total Revenue by Category', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Category', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${height:.2f}',
             ha='center', va='bottom', fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/category_sales.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/category_sales.png")

# 2. Sales Over Time - Line Chart
print("\n2. Creating Line Chart: Sales Over Time...")
plt.figure(figsize=(12, 6))
daily_sales = df.groupby('Date')['Total_Revenue'].sum()
plt.plot(daily_sales.index, daily_sales.values, marker='o', linewidth=2.5, 
         markersize=10, color='#FF6B6B', markerfacecolor='#FFD93D', 
         markeredgewidth=2, markeredgecolor='#FF6B6B')
plt.title('Daily Sales Revenue Trend', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Date', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3)
# Add value labels
for date, revenue in zip(daily_sales.index, daily_sales.values):
    plt.text(date, revenue + 5, f'${revenue:.2f}', 
             ha='center', va='bottom', fontsize=9, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/sales_over_time.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/sales_over_time.png")

# 3. Top 3 Products - Horizontal Bar Chart
print("\n3. Creating Bar Chart: Top 3 Products...")
plt.figure(figsize=(10, 6))
top_products = df.groupby('Product')['Total_Revenue'].sum().sort_values(ascending=True).tail(3)
colors_prod = ['#95E1D3', '#F38181', '#FFD93D']
bars = plt.barh(top_products.index, top_products.values, color=colors_prod, edgecolor='black', linewidth=1.5)
plt.title('Top 3 Best Selling Products by Revenue', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.ylabel('Product', fontsize=12, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
# Add value labels
for bar in bars:
    width = bar.get_width()
    plt.text(width, bar.get_y() + bar.get_height()/2.,
             f'${width:.2f}',
             ha='left', va='center', fontsize=11, fontweight='bold', 
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='black'))
plt.tight_layout()
plt.savefig('charts/top_products.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/top_products.png")

# 4. Category Distribution - Pie Chart
print("\n4. Creating Pie Chart: Category Distribution...")
plt.figure(figsize=(10, 8))
category_counts = df.groupby('Category')['OrderID'].count()
colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1']
explode = (0.05, 0.05, 0.05)
wedges, texts, autotexts = plt.pie(category_counts.values, labels=category_counts.index, 
                                     autopct='%1.1f%%', startangle=90, colors=colors_pie,
                                     explode=explode, shadow=True, textprops={'fontsize': 12, 'fontweight': 'bold'})
plt.title('Order Distribution by Category', fontsize=16, fontweight='bold', pad=20)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(14)
    autotext.set_fontweight('bold')
plt.tight_layout()
plt.savefig('charts/category_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/category_distribution.png")

# 5. Country Sales - Bar Chart
print("\n5. Creating Bar Chart: Sales by Country...")
plt.figure(figsize=(12, 6))
country_revenue = df.groupby('Country')['Total_Revenue'].sum().sort_values(ascending=False)
colors_country = plt.cm.Spectral(range(len(country_revenue)))
bars = plt.bar(country_revenue.index, country_revenue.values, color=colors_country, 
               edgecolor='black', linewidth=1.5)
plt.title('Total Revenue by Country', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Country', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3)
# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${height:.2f}',
             ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/country_sales.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/country_sales.png")

# 6. Customer Age Distribution - Histogram
print("\n6. Creating Histogram: Customer Age Distribution...")
plt.figure(figsize=(10, 6))
plt.hist(df['Customer_Age'], bins=8, color='#6C5CE7', edgecolor='black', linewidth=1.5, alpha=0.7)
plt.axvline(df['Customer_Age'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Customer_Age"].mean():.1f}')
plt.title('Customer Age Distribution', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Age', fontsize=12, fontweight='bold')
plt.ylabel('Frequency', fontsize=12, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('charts/age_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/age_distribution.png")

# 7. Price vs Quantity Scatter Plot
print("\n7. Creating Scatter Plot: Price vs Quantity...")
plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['Price'], df['Quantity'], s=df['Total_Revenue']*2, 
                     c=df['Total_Revenue'], cmap='viridis', alpha=0.6, 
                     edgecolors='black', linewidth=1.5)
plt.colorbar(scatter, label='Total Revenue ($)')
plt.title('Price vs Quantity (bubble size = revenue)', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Price ($)', fontsize=12, fontweight='bold')
plt.ylabel('Quantity', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)
# Add product labels
for idx, row in df.iterrows():
    plt.annotate(row['Product'], (row['Price'], row['Quantity']), 
                fontsize=8, ha='center', va='bottom')
plt.tight_layout()
plt.savefig('charts/price_quantity_scatter.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/price_quantity_scatter.png")

# 8. Revenue Heatmap by Category and Country
print("\n8. Creating Heatmap: Revenue by Category and Country...")
plt.figure(figsize=(12, 6))
heatmap_data = df.pivot_table(values='Total_Revenue', index='Category', 
                               columns='Country', aggfunc='sum', fill_value=0)
sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='YlOrRd', 
            linewidths=1, linecolor='black', cbar_kws={'label': 'Revenue ($)'})
plt.title('Revenue Heatmap: Category vs Country', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Country', fontsize=12, fontweight='bold')
plt.ylabel('Category', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/category_country_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✓ Saved: charts/category_country_heatmap.png")

print("\n✓ Phase 3 complete - All visualizations created successfully!")
print(f"✓ Total charts created: 8")
