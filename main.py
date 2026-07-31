import pandas as pd
import numpy as np
df=pd.read_csv('Dataset for Data Analytics - Sheet1.csv')
print("First 5 rows")
print(df.head())
print("\n Dataset Summary")
print(df.info())

print("\n checking missing values")
print(df.isnull().sum())
df['CouponCode']=df['CouponCode'].fillna('NO_COUPON')
print("\n missing values after cleaning:")
print(df['CouponCode'].isnull().sum())

duplicated_counts=df.duplicated().sum()
print("\n Duplicated Rows")
print("Number of duplicated rows:",duplicated_counts)

df['Date']=pd.to_datetime(df['Date'])
print("\n Updated Data Types")
print(df.dtypes['Date'])

df.to_csv('cleaned_dataset.csv',index=False)
print("\n Success")
print("cleaned dataset saved as 'cleaned_dataset.csv'")

print("\n numerical summary statistics")
print(df.describe())

print("\n top product by order count")
print(df['Product'].value_counts())

print("\n Total revenue per product")
product_revenue = df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False)
print(product_revenue)

print("\n Total revenue per payment method")
payment_revenue = df.groupby('PaymentMethod')['TotalPrice'].sum().sort_values(ascending=False)
print(payment_revenue)

import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
product_revenue.plot(kind='bar',color='skyblue',edgecolor='black')
plt.title('Total Revenue by Product',fontsize=14)
plt.xlabel('Product', fontsize=12)
plt.ylabel('Total Revenue($)',fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('revenue_by_product.png')
plt.show()
print("\n Chart created")
print("Chart saved as 'revenue_by_product.png'")

plt.figure(figsize=(7, 7))
payment_revenue.plot(kind='pie', autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'], startangle=140)
plt.title('Revenue Share by Payment Method', fontsize=14)
plt.ylabel('')  
plt.tight_layout()
plt.savefig('payment_method_share.png')
plt.show()

print("\n" + "="*45)
print("          PROJECT EDA SUMMARY REPORT          ")
print("="*45)
print(f"Total Orders Analyzed: {len(df)}")
print(f"Total Revenue Generated: ${df['TotalPrice'].sum():,.2f}")
print(f"Average Order Value: ${df['TotalPrice'].mean():,.2f}")
print(f"Top Product by Units Sold: {df['Product'].value_counts().index[0]} ({df['Product'].value_counts().iloc[0]} orders)")
print(f"Top Product by Total Revenue: {product_revenue.index[0]} (${product_revenue.iloc[0]:,.2f})")
print(f"Most Popular Payment Method: {payment_revenue.index[0]} (${payment_revenue.iloc[0]:,.2f})")
print("="*45)