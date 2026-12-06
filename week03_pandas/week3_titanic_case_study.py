# Tutorial: 3.2
# Case Study: Titanic Passenger Survival Analysis
import pandas as pd
import seaborn as sns

df = sns.load_dataset('titanic')
print(df.head())

#Task 1 - Dataset Understanding
print(df.shape)
print(df.columns)
print(df.head())
# The target variable is survived.

#Task 2 - Data Quality & Missing Values
print(df.isna().sum())
# age, embarked, deck and embark_town have missing values.
# I filled age with the median so I don't lose those rows.
df['age'] = df['age'].fillna(df['age'].median())

#Task 3 - Survival Rates by Category
print(df.groupby('sex')['survived'].mean())
print(df.groupby('class')['survived'].mean())
print(df.groupby('embark_town')['survived'].mean())

#Task 4 - Filtering & Queries
# 1) female AND first class
female_first = df[(df['sex'] == 'female') & (df['pclass'] == 1)]
print(len(female_first))

# 2) survival rate of children
children = df[df['age'] < 16]
print(children['survived'].mean())

# 3) survival rate of males in third class
male_third = df.query("sex == 'male' and pclass == 3")
print(male_third['survived'].mean())

#Task 5 - Derived Column: Child vs Adult
df['age_group'] = 'adult'
df.loc[df['age'] < 16, 'age_group'] = 'child'
print(df.groupby('age_group')['survived'].mean())

#Task 6 - Advanced Group Insight
summary = df.groupby(['class', 'sex'])['survived'].agg(['count', 'mean'])
summary = summary.sort_values('mean', ascending=False)
print(summary)

#Task 7 - Final Reporting Output
report = summary.reset_index()
report.columns = ['class', 'sex', 'passenger_count', 'survival_rate']
report = report[['sex', 'class', 'passenger_count', 'survival_rate']]
report = report.sort_values('survival_rate', ascending=False)
print(report)
