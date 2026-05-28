import pandas as pd

df = pd.read_csv("data/Amazon Sale Report.csv", low_memory=False)

# ----------------- Data Cleaning -----------------

# Droping the useless columns
df.drop(columns = ['Unnamed: 22'], inplace = True, errors = 'ignore')

# fix column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# convert date columns to datetime
df['date'] = pd.to_datetime(df['date'], format='%m-%d-%y', errors='coerce')

# removing cancelled orders
df = df[df['status'] != 'Cancelled']


# handle missing values
df.dropna(subset=['amount', 'qty'], inplace=True)

# convert amount and qty to numeric
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df['qty'] = pd.to_numeric(df['qty'], errors='coerce')

# remove duplicates
df.drop_duplicates(inplace=True)

# ceate new columns
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month

# saving the cleaned data
df.to_csv("data/cleaned_amazon_sales.csv", index=False)

print("Cleaned data shape:", df.shape)
print("Cleaning done. Cleaned data saved to 'data/cleaned_amazon_sales.csv'")