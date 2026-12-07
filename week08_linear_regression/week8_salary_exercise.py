# Week 8 - Exercise: salary dataset
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

#Read the datasets
dataset=pd.read_csv("Salary_Data.csv")
print(dataset.head())
print(dataset.isnull().sum())
print(dataset.shape)

#Plot Experience vs Salary
x1 = dataset.iloc[:, 0].values
y1 = dataset.iloc[:, 1].values
plt.scatter(x1,y1,label='Experience',color='Green',s=50)
plt.xlabel('YearsExperience')
plt.ylabel('Salary')
plt.title('Experience vs Salary')
plt.legend()
plt.show()

#X-Independent variable
X = dataset.iloc[:, 0:1].values
#y-dependent or target variable
y = dataset.iloc[:, 1].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=123)

regressor = LinearRegression()
regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)

print('Coefficients: ', regressor.coef_)
print("Mean squared error: %.2f" % np.mean((regressor.predict(X_test) - y_test) ** 2))
print('Variance score: %.2f' % regressor.score(X_test, y_test))

#Plot test data vs predictions
plt.scatter(X_test,y_test,label='Test data',color='Orange',s=50)
plt.plot(X_test,y_pred,label='Prediction',color='Blue')
plt.xlabel('YearsExperience')
plt.ylabel('Salary')
plt.title('Test data vs Predictions')
plt.legend()
plt.show()
