# -1-  Filling missing values would be the hardest because you need more information about the data, like why is it missing? And how much is missing, in this case filling 2% with the mean is not as tough of a call, but if like 35% was missing thats much harder. 

# -2- The comments are pretty simple and straightforward and explain my decisions and what i did. This is there for if someone is looking over code I made they can see why i cleared or removed certain things. Keeping the work transparent, something I think is important across any field. 

# -3- You dont expect negative revenue, but the lab instructions cleared it up and gave a real-world use case where revenue can be negative, meaning a negative number is not always automatically an error. 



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

# Exercise 3
print("Before:", df.shape)

# fills in the missing things with the avrage of the quantity sold column, because its only 2% of the data, so it should be fine to fill in the missing values with the average.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# drops the rows with missing values in the order_id and order_date columns, because we need both to track the order and when it was made, so we can't fill in those values with anything else.
df = df.dropna(subset=["order_id", "order_date"])


print("After:", df.shape)
print(df.isnull().sum())


# Exercise 4
df["order_date"] = pd.to_datetime(df["order_date"], errors='coerce')
print("Dates that became NaT after conversion:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5

print("Duplicate rows before dropping:", df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicate rows after dropping:", df.duplicated().sum())

print("Number of rows after dropping duplicates:", df.shape)


# Exercise 6

print(df.describe())

# lab said 9999 was a placeholder, so we need to remove rows 

# negative numbers are also real money going back to customers and should be kept 


df = df[df["quantity_sold"] != 9999]

# Exercise 7

df.to_csv("data/clean_sales.csv", index=False)

saved_df = pd.read_csv("data/clean_sales.csv")
saved_df.info()

saved_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
saved_df.info()

