import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans

# Load data
df = pd.read_csv('../data/SampleSuperstore.csv')

df['Order Date'] = pd.to_datetime(df['Order Date'])
df = df.sort_values('Order Date')

# ---------- Forecasting ----------
df['Month_Num'] = np.arange(len(df))

X = df[['Month_Num']]
y = df['Sales']

model = LinearRegression()
model.fit(X, y)

future = np.arange(len(df), len(df)+10).reshape(-1,1)
forecast = model.predict(future)

print("\nFuture Sales Forecast:")
print(forecast)

# ---------- Customer Segmentation ----------
customer_data = df.groupby('Customer Name').agg({
    'Sales': 'sum',
    'Profit': 'sum'
}).reset_index()

kmeans = KMeans(n_clusters=3, random_state=0)
customer_data['Cluster'] = kmeans.fit_predict(customer_data[['Sales','Profit']])

print("\nCustomer Segments:")
print(customer_data.head())

# ---------- Loss Analysis ----------
loss_products = df[df['Profit'] < 0]

print("\nLoss Making Products:")
print(loss_products[['Product Name', 'Profit']].head())