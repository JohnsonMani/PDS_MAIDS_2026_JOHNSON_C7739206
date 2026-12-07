import pandas as pd

# using list
product_data=[['e-book', 2000], ['plants', 6000], ['Pencil', 3000]] #
#2d list, similar to 2d array
indexes=[1,2,3]
columns_name=['product', 'unit_sold']
product_df = pd.DataFrame(data=product_data, index=indexes,
columns=columns_name)
print(product_df)

# using dictionaries
product_data={'product': ['e-book', 'plants', 'Pencil'], 'unit_sold':
[2000, 5000, 3000]}
product_df = pd.DataFrame(data=product_data)
print(product_df)

# using numpy array
import numpy as np
products = np.array([['', 'product', 'unit_sold'],[1, 'E-book', 2000],[2, 'Plants', 6000],
    [3, 'Pencil', 3000]
])

product_pf = pd.DataFrame( data=products[1:, 1:],index=products[1:, 0],
    columns=products[0, 1:])

print(product_pf) # output is same as of first case

# Dataframe: We import data from external sources such as flat files, csv, xls, json etc..
df = pd.read_csv('data/dirtydata.csv')
print(df.head(10))

#Print information about the data:
print(df.info())
print(df.isna().sum())
print(df.duplicated())
# The data set contains some empty cells and duplicate values.

# Remove Rows
new_df = df.dropna()
print(new_df.to_string())

# Replace Empty Values
# Replace NULL values with the number 130:
df_new = df.fillna(130)
print(df_new.to_string())

# Replace Only For Specified Columns
print(df["Calories"].fillna(130))

# Replace Using Mean, Median, or Mode
x = df["Calories"].mean()
print(x)
x = df["Calories"].median()
print(x)
x = df["Calories"].mode()[0]
print(x)
# Calculate the MEAN, and replace any empty values with it:
x = df["Calories"].mean()
df["Calories"] = df["Calories"].fillna(x)

# Data of Wrong Format
# Convert Into a Correct Format
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
print(df.to_string())

# Removing Rows
# Remove rows with a NULL value in the "Date" column:
df.dropna(subset=['Date'], inplace = True)

# Replacing Values
# Set "Duration" = 45 in row 7:
df.loc[7, 'Duration'] = 45

# If the value is higher than 120, set it to 120:
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.loc[x, "Duration"] = 120

# Removing Rows
# Delete rows where "Duration" is higher than 120:
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True)

# Discovering Duplicates
print(df.duplicated())

# Removing Duplicates
df.drop_duplicates(inplace = True)

print(df.to_string())
