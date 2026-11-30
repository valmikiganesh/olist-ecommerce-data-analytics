import pyodbc

print("Available SQL Server Drivers:")
print(pyodbc.drivers())

import pyodbc
print(pyodbc.drivers())

import pyodbc

connection = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=ASUS_TUF\\SQLEXPRESS02;'
    'DATABASE=Olist_Analytics;'
    'Trusted_Connection=yes;'
)

print("Connected to SQL Server successfully!")

connection.close()


import pyodbc
import pandas as pd

# Connect to SQL Server
connection = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=ASUS_TUF\\SQLEXPRESS02;'
    'DATABASE=Olist_Analytics;'
    'Trusted_Connection=yes;'
)

# Load orders data
query = "SELECT * FROM olist_orders_dataset"

orders = pd.read_sql_query(query, connection)

# Display the data
print(orders.head())

# Display dataset dimensions
print("Dataset Shape:", orders.shape)

connection.close()



import pyodbc
import pandas as pd

# SQL Server Connection
connection = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=ASUS_TUF\\SQLEXPRESS02;'
    'DATABASE=Olist_Analytics;'
    'Trusted_Connection=yes;'
)

# Load Orders Dataset
orders = pd.read_sql_query(
    "SELECT * FROM olist_orders_dataset",
    connection
)

# Dataset Exploration
print("\n--- Dataset Information ---")
print(orders.info())

print("\n--- Missing Values ---")
print(orders.isnull().sum())

print("\n--- Statistical Summary ---")
print(orders.describe(include="all"))

connection.close()


import pyodbc
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# SQL Server connection
connection = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=ASUS_TUF\\SQLEXPRESS02;'
    'DATABASE=Olist_Analytics;'
    'Trusted_Connection=yes;'
)

# Load datasets
orders = pd.read_sql_query("SELECT * FROM olist_orders_dataset", connection)
items = pd.read_sql_query("SELECT * FROM olist_order_items_dataset", connection)
payments = pd.read_sql_query("SELECT * FROM olist_order_payments_dataset", connection)
reviews = pd.read_sql_query("SELECT * FROM olist_order_reviews_dataset", connection)
customers = pd.read_sql_query("SELECT * FROM olist_customers_dataset", connection)
products = pd.read_sql_query("SELECT * FROM olist_products_dataset", connection)
sellers = pd.read_sql_query("SELECT * FROM olist_sellers_dataset", connection)

connection.close()

print("All datasets loaded successfully!")

print("Orders:", orders.shape)
print("Items:", items.shape)
print("Payments:", payments.shape)
print("Reviews:", reviews.shape)
print("Customers:", customers.shape)
print("Products:", products.shape)
print("Sellers:", sellers.shape)


# Convert date columns
date_columns = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column], errors='coerce'
    )

# Missing values
print("\nMissing Values in Orders:")
print(orders.isnull().sum())

# Duplicate checks
print("\nDuplicate Orders:", orders['order_id'].duplicated().sum())
print("Duplicate Items:", items.duplicated().sum())

# Data types
print("\nOrders Data Types:")
print(orders.dtypes)


# Aggregate items by order
order_items_summary = items.groupby('order_id').agg(
    Order_Revenue=('price', 'sum'),
    Freight_Value=('freight_value', 'sum'),
    Total_Items=('order_item_id', 'count')
).reset_index()

# Merge with orders
order_analysis = orders.merge(
    order_items_summary,
    on='order_id',
    how='left'
)

print("\nOrder Analysis Dataset:")
print(order_analysis.head())

print("\nShape:", order_analysis.shape)


total_orders = orders['order_id'].nunique()
total_revenue = items['price'].sum()
total_freight = items['freight_value'].sum()
total_items = len(items)
average_order_value = total_revenue / total_orders

delivered_orders = (orders['order_status'] == 'delivered').sum()

delivery_rate = delivered_orders * 100 / total_orders

print("\n--- Olist KPIs ---")
print("Total Orders:", total_orders)
print("Total Product Revenue:", round(total_revenue, 2))
print("Total Freight:", round(total_freight, 2))
print("Total Items:", total_items)
print("Average Order Value:", round(average_order_value, 2))
print("Delivered Orders:", delivered_orders)
print("Delivery Rate:", round(delivery_rate, 2), "%")


# Merge items with purchase dates
monthly_data = items.merge(
    orders[['order_id', 'order_purchase_timestamp']],
    on='order_id',
    how='inner'
)

monthly_data['Purchase_Month'] = (
    monthly_data['order_purchase_timestamp'].dt.to_period('M')
)

monthly_revenue = monthly_data.groupby('Purchase_Month')['price'].sum()

print("\n--- Monthly Revenue ---")
print(monthly_revenue)


payment_analysis = payments.groupby('payment_type').agg(
    Transactions=('payment_type', 'count'),
    Total_Payment=('payment_value', 'sum'),
    Average_Payment=('payment_value', 'mean')
).sort_values('Total_Payment', ascending=False)

print("\n--- Payment Analysis ---")
print(payment_analysis)


review_analysis = reviews['review_score'].value_counts().sort_index()

review_percentage = (
    reviews['review_score'].value_counts(normalize=True).sort_index() * 100
)

print("\n--- Review Distribution ---")
print(review_analysis)

print("\n--- Review Percentage ---")
print(review_percentage.round(2))


# Merge items with products
category_data = items.merge(
    products[['product_id', 'product_category_name']],
    on='product_id',
    how='left'
)

category_revenue = category_data.groupby(
    'product_category_name'
).agg(
    Total_Revenue=('price', 'sum'),
    Total_Items=('order_item_id', 'count')
).sort_values('Total_Revenue', ascending=False)

print("\n--- Top 10 Categories ---")
print(category_revenue.head(10))


delivered = orders[
    (orders['order_status'] == 'delivered') &
    (orders['order_delivered_customer_date'].notna())
].copy()

delivered['Delivery_Days'] = (
    delivered['order_delivered_customer_date'] -
    delivered['order_purchase_timestamp']
).dt.days

print("\n--- Delivery Analysis ---")
print("Average Delivery Days:", delivered['Delivery_Days'].mean())
print("Minimum Delivery Days:", delivered['Delivery_Days'].min())
print("Maximum Delivery Days:", delivered['Delivery_Days'].max())


delivered['Delivery_Performance'] = np.where(
    delivered['order_delivered_customer_date'] <=
    delivered['order_estimated_delivery_date'],
    'On Time or Early',
    'Late'
)

delivery_performance = delivered['Delivery_Performance'].value_counts()

print("\n--- Delivery Performance ---")
print(delivery_performance)

print("\n--- Delivery Percentages ---")
print(
    (delivery_performance / delivery_performance.sum() * 100).round(2)
)


customer_orders = orders.merge(
    customers[['customer_id', 'customer_unique_id']],
    on='customer_id',
    how='left'
)

customer_frequency = customer_orders.groupby(
    'customer_unique_id'
)['order_id'].nunique()

repeat_customers = customer_frequency[customer_frequency > 1]

one_time_customers = customer_frequency[customer_frequency == 1]

print("\n--- Customer Analysis ---")
print("Unique Customers:", customer_frequency.shape[0])
print("One-Time Customers:", len(one_time_customers))
print("Repeat Customers:", len(repeat_customers))
print("Repeat Customer Percentage:",
      round(len(repeat_customers) * 100 / len(customer_frequency), 2))


seller_analysis = items.groupby('seller_id').agg(
    Total_Revenue=('price', 'sum'),
    Total_Items=('order_item_id', 'count')
).sort_values('Total_Revenue', ascending=False)

print("\n--- Top 10 Sellers ---")
print(seller_analysis.head(10))


freight_percentage = total_freight * 100 / total_revenue

print("\n--- Freight Analysis ---")
print("Total Freight:", round(total_freight, 2))
print("Total Revenue:", round(total_revenue, 2))
print("Freight Percentage:", round(freight_percentage, 2), "%")


order_status_analysis = orders['order_status'].value_counts()

print("\n--- Order Status Analysis ---")
print(order_status_analysis)

print("\n--- Order Status Percentage ---")
print(
    (order_status_analysis / order_status_analysis.sum() * 100).round(2)
)



cancelled_orders = (orders['order_status'] == 'canceled').sum()

cancellation_rate = cancelled_orders * 100 / total_orders

print("\n--- Cancellation Analysis ---")
print("Cancelled Orders:", cancelled_orders)
print("Cancellation Rate:", round(cancellation_rate, 2), "%")


plt.figure(figsize=(12, 6))

monthly_revenue.index = monthly_revenue.index.astype(str)

plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o')

plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('monthly_revenue.png', dpi=300)
plt.show()


plt.figure(figsize=(8, 5))

payment_analysis['Total_Payment'].plot(kind='bar')

plt.title('Revenue by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Payment Value')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('payment_analysis.png', dpi=300)
plt.show()


plt.figure(figsize=(8, 5))

review_analysis.plot(kind='bar')

plt.title('Customer Review Score Distribution')
plt.xlabel('Review Score')
plt.ylabel('Number of Reviews')
plt.tight_layout()

plt.savefig('review_distribution.png', dpi=300)
plt.show()


plt.figure(figsize=(7, 5))

delivery_performance.plot(kind='bar')

plt.title('Delivery Performance')
plt.xlabel('Delivery Status')
plt.ylabel('Number of Orders')
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig('delivery_performance.png', dpi=300)
plt.show()


top_categories = category_revenue.head(10)

plt.figure(figsize=(10, 6))

top_categories['Total_Revenue'].sort_values().plot(kind='barh')

plt.title('Top 10 Product Categories by Revenue')
plt.xlabel('Revenue')
plt.ylabel('Product Category')
plt.tight_layout()

plt.savefig('top_categories.png', dpi=300)
plt.show()


# Export analysis results

monthly_revenue.to_csv('monthly_revenue.csv')

payment_analysis.to_csv('payment_analysis.csv')

review_analysis.to_csv('review_analysis.csv')

category_revenue.to_csv('category_revenue.csv')

delivery_performance.to_csv('delivery_performance.csv')

seller_analysis.to_csv('seller_analysis.csv')

customer_frequency.to_csv('customer_frequency.csv')

order_status_analysis.to_csv('order_status_analysis.csv')

print("\nAnalysis results exported successfully!")
