import pandas as pd
import seaborn as sns

df = sns.load_dataset('tips')
print(df.head())

#Task 1 - First Look at the Dataset
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())

# 1) How many rows and columns are in the dataset?
# 244 rows and 7 columns
# 2) Which columns are numeric?
# total_bill, tip and size
# 3) Which columns are categorical?
# sex, smoker, day and time

#Task 2 - Selection & Indexing
print(df[['total_bill', 'tip', 'day', 'time']].head())
print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ['total_bill', 'tip']])

# Mini-task
print(df.tail(5))
print(df.loc[20:30, ['total_bill', 'size']])

#Task 4 - Filtering & Querying
print(df[df['day'] == 'Sun'])
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])

print(df.query("day == 'Sun' and total_bill > 20"))

# Mini-task
dinner = df.query("time == 'Dinner' and total_bill > 25")
print(dinner)
print(len(dinner))

#Part 5 - Summary & Groups
print(df.describe())
print(df.groupby('day')['tip'].mean())
print(df.groupby('sex')[['total_bill', 'tip']].mean())

# Mini-Challenge
print(df.groupby('time')['total_bill'].mean())
# 1) Sun, about 3.26
# 2) Dinner, about 20.80

#Reflection and Discussion
# Question 1: What is the difference between selection and filtering?
# Selection is choosing rows/columns by name or position. Filtering keeps
# only the rows where a condition is true.

# Question 2 : Why might query() be useful?
# Fewer brackets, the condition reads like a sentence.

# Question 3: What is one insight you discovered from groupby()?
# People tip the most on Sunday.
