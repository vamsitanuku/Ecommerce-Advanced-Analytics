import pandas as pd

# Load data
df = pd.read_csv('../data/SampleSuperstore.csv')

# Cleaning
df.drop_duplicates(inplace=True)
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Feature Engineering
df['Month'] = df['Order Date'].dt.to_period('M')
df['Profit_Margin'] = df['Profit'] / df['Sales']

# Analysis
print("\nSales by Category:")
print(df.groupby('Category')['Sales'].sum())

print("\nProfit by Region:")
print(df.groupby('Region')['Profit'].sum())

print("\nMonthly Sales:")
print(df.groupby('Month')['Sales'].sum())