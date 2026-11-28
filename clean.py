# Exercise 1 
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# 4800 total entires and quantity sold is at 4706, so there are 94 missing values in the quantity sold column, or about 2% of the data
# Order ID has 31 missing values, which is about 0.6% of the data.
# Order date has 25 missing values, which is about 0.5% of the data.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())