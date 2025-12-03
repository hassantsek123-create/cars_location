import pandas as pd
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime

print("=" * 80)
print("PHASE 4: GENERATING PDF REPORT")
print("=" * 80)

# Load data
df = pd.read_csv('sales_data_cleaned.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Total_Revenue'] = df['Price'] * df['Quantity']

# Create PDF
pdf_filename = 'sales_analysis_report.pdf'
doc = SimpleDocTemplate(pdf_filename, pagesize=letter,
                       rightMargin=0.5*inch, leftMargin=0.5*inch,
                       topMargin=0.5*inch, bottomMargin=0.5*inch)

# Container for the 'Flowable' objects
elements = []

# Define styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#2C3E50'),
    spaceAfter=30,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=16,
    textColor=colors.HexColor('#34495E'),
    spaceAfter=12,
    spaceBefore=12,
    fontName='Helvetica-Bold'
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=styles['Normal'],
    fontSize=10,
    spaceAfter=6,
    alignment=TA_LEFT
)

# Title Page
print("\n1. Creating title page...")
elements.append(Spacer(1, 1*inch))
title = Paragraph("SALES DATA ANALYSIS REPORT", title_style)
elements.append(title)
elements.append(Spacer(1, 0.3*inch))

subtitle = Paragraph(f"<b>Analysis Date:</b> {datetime.now().strftime('%B %d, %Y')}", 
                     ParagraphStyle('subtitle', parent=styles['Normal'], 
                                   fontSize=12, alignment=TA_CENTER))
elements.append(subtitle)
elements.append(Spacer(1, 0.2*inch))

dataset_info = Paragraph("<b>Dataset:</b> sales_data.csv<br/><b>Period:</b> January 5-10, 2024<br/><b>Total Records:</b> 10", 
                        ParagraphStyle('info', parent=styles['Normal'], 
                                      fontSize=11, alignment=TA_CENTER))
elements.append(dataset_info)
elements.append(PageBreak())

# Page 1: Category Sales
print("2. Adding Category Sales visualization...")
elements.append(Paragraph("1. SALES BY CATEGORY", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/category_sales.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Electronics leads with $389.87 in revenue (54.2%), followed by Fashion at $268.43 (37.3%).", normal_style))
elements.append(PageBreak())

# Page 2: Sales Over Time
print("3. Adding Sales Over Time visualization...")
elements.append(Paragraph("2. DAILY SALES TREND", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/sales_over_time.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Peak sales occurred on January 7th ($213.49) with 2 orders. Sales show fluctuation throughout the period.", normal_style))
elements.append(PageBreak())

# Page 3: Top Products
print("4. Adding Top Products visualization...")
elements.append(Paragraph("3. TOP 3 BEST SELLING PRODUCTS", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/top_products.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Shoes ($178.50), Monitor ($159.99), and Headphones ($99.98) are the top revenue generators.", normal_style))
elements.append(PageBreak())

# Page 4: Category Distribution
print("5. Adding Category Distribution visualization...")
elements.append(Paragraph("4. ORDER DISTRIBUTION BY CATEGORY", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/category_distribution.png', width=6*inch, height=4.5*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Electronics and Fashion each account for 40% of orders, while Accessories represent 20%.", normal_style))
elements.append(PageBreak())

# Page 5: Country Sales
print("6. Adding Country Sales visualization...")
elements.append(Paragraph("5. REVENUE BY COUNTRY", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/country_sales.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Morocco dominates with $368.41 (51.2% of total revenue) from 5 orders, indicating strong market presence.", normal_style))
elements.append(PageBreak())

# Page 6: Age Distribution
print("7. Adding Age Distribution visualization...")
elements.append(Paragraph("6. CUSTOMER AGE DISTRIBUTION", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/age_distribution.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Average customer age is 29 years, with most customers in the 22-34 age range (young adults).", normal_style))
elements.append(PageBreak())

# Page 7: Price vs Quantity Scatter
print("8. Adding Price vs Quantity visualization...")
elements.append(Paragraph("7. PRICE VS QUANTITY ANALYSIS", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/price_quantity_scatter.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Lower-priced items (Socks) sell in higher quantities, while premium items (Monitor, Shoes) generate high revenue despite lower quantities.", normal_style))
elements.append(PageBreak())

# Page 8: Heatmap
print("9. Adding Category-Country Heatmap...")
elements.append(Paragraph("8. REVENUE HEATMAP: CATEGORY × COUNTRY", heading_style))
elements.append(Spacer(1, 0.1*inch))
elements.append(Image('charts/category_country_heatmap.png', width=6.5*inch, height=4*inch))
elements.append(Spacer(1, 0.1*inch))
elements.append(Paragraph("<b>Key Insight:</b> Morocco shows strong performance across all categories, particularly in Fashion. Germany shows high Electronics revenue from a single Monitor purchase.", normal_style))

# Build PDF
doc.build(elements)

print(f"\n✓ Phase 4 complete - PDF report generated successfully!")
print(f"✓ Report saved as: {pdf_filename}")
