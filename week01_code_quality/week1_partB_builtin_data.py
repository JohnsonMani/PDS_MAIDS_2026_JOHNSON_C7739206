import pandas as pd
import seaborn as sns

# Task 2: Loading Built-in Datasets
iris = sns.load_dataset('iris')
print(iris.head())

# - What does one row represent in this dataset?
# One flower.
# - What does one column represent?
# One measurement, e.g. sepal_length. The last column is the species.
# - How many rows and columns does the dataset have?
# 150 rows and 5 columns.

# Task 3: Understanding Dataset Structure
print(iris.shape)
print(iris.columns)
print(iris.dtypes)
print(iris.info())
# Ans: 4 float columns with the measurements, and species as text.
# All 150 rows are non-null so nothing is missing.

# Task 4: Data Selection and Indexing
print(iris.iloc[0])
print(iris.iloc[10:20])
print(iris[['sepal_length', 'petal_length']])

# Task 5: Conditional Filtering
setosa = iris[iris['species'] == 'setosa']
print(setosa)
print(len(setosa))

long_sepal = iris[iris['sepal_length'] > 5]
print(long_sepal)
print(len(long_sepal))

both = iris[(iris['species'] == 'setosa') & (iris['sepal_length'] > 5)]
print(both)
print(len(both))

# Task 6: Missing Data Awareness
print(iris.isna().sum())
# Ans: None here, iris is a clean dataset. Real data usually has gaps and
# most models give an error or a wrong result with NaN, so I'd check first.

# Reflection & Diagnostic Check
# - Why is it important to understand data before modelling?
# Ans: Otherwise the model learns from wrong types or bad rows and I
# wouldn't notice.
# - What is the difference between selecting rows and filtering rows?
# Ans: Selecting is by position, like iloc[10:20]. Filtering is by a
# condition on the values, like species == 'setosa'.
# - What questions would you ask about a dataset before analysis?
# Ans: Where it came from, what one row means, which column is the target
# and if anything is missing.
