# Week 4 - Exercise
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Section A
# Q1. Correlation Syntax
df = sns.load_dataset('iris')
print(df.corr(numeric_only=True))
# numeric_only=True skips the text columns. Without it corr() gives an
# error because of species.

# Q2. Correlation Strength
# Which pair has the strongest relationship?  X1 and X2 (0.92)
# Does negative correlation mean weak relationship?  No. -0.91 is nearly
# as strong as 0.92, the minus is just the direction.
# Would you keep both X1 and X2?  I'd drop one. At 0.92 they say almost
# the same thing (multicollinearity).

# Section B - Outlier Investigation
salary = pd.DataFrame({
 "Salary": [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})
print(salary["Salary"].mean())
print(salary["Salary"].median())
print(salary["Salary"].std())
print(salary["Salary"].skew())

# Add an executive salary of 250,000
salary.loc[len(salary)] = 250000
print(salary["Salary"].mean())
print(salary["Salary"].median())
print(salary["Salary"].std())
print(salary["Salary"].skew())

# Which measure changed most?  The std, about 1323 to 77791. The mean
# nearly doubled as well.
# Which changed least?  The median, 30000 to 30250.
# Why is skewness sensitive?  One huge value makes a long tail on the
# right. It went from 0 to 2.83.

# Section C - Normal Distribution Application
scores = np.random.normal(65, 8, 1000)
plt.hist(scores, bins=30)
plt.title("Exam scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

# % of students scoring above 80
print((scores > 80).mean() * 100)
# % scoring below 50
print((scores < 50).mean() * 100)

# What does changing sigma to 15 do?  Wider spread, so a lot more students
# land above 80 and below 50.
# What does changing mean to 75 do?  Everything shifts 10 marks to the
# right. Far more get above 80.

# Section D - Mini Analyst Report
# - For salaries the median says more than the mean.
# - One extra salary took the std from about 1.3k to 78k.
# - Skew of 2.83 = long tail on the right.
# - Petal length and petal width move together (0.96).
# - With mean 65 and std 8 only around 3% score above 80.
# - The 250000 salary is real, not a typo, so I'd keep it but report it separately.
