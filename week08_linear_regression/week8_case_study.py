# Mini Case Study: Predict Student Exam Scores
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

#Task 1 - Create Dataset
data = {
 "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
 "Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}
df = pd.DataFrame(data)
print(df)
# Which column is the feature (X)?  Hours_Studied
# Which column is the target variable (y)?  Exam_Score

#Task 2 - Visualise the Data
plt.scatter(df["Hours_Studied"], df["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()
# Is the relationship roughly linear?
# Yes, the points are nearly on a straight line.

#Task 3 - Prepare Training Data
X = df[["Hours_Studied"]]
y = df["Exam_Score"]
# X = feature, the input the model learns from
# y = target, the value we want to predict

#Task 4 - Split the Dataset
X_train, X_test, y_train, y_test = train_test_split(
 X, y, test_size=0.2, random_state=42
)
# Why do we split data into training and testing sets?
# So we can test it on data it hasn't seen. Testing on the training rows
# doesn't prove anything.

#Task 5 - Train the Model
model = LinearRegression()
model.fit(X_train, y_train)

#Task 6 - Make Predictions
predictions = model.predict(X_test)
print(predictions)

#Task 7 - Evaluate the Model
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)
# MSE measures prediction error, lower is better
# R2 measures model fit, closer to 1 is better

#Task 8 - Visualise the Regression Line
plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.show()

#Task 9 - Make a Prediction
print(model.predict([[7.5]]))

#Challenge 1
data2 = {
 "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
 "Attendance": [50,60,55,70,65,80,75,90,85,95],
 "Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}
df2 = pd.DataFrame(data2)
X2 = df2[["Hours_Studied", "Attendance"]]
y2 = df2["Exam_Score"]
model2 = LinearRegression()
model2.fit(X2, y2)
print(model2.coef_)
print(model2.score(X2, y2))

#Challenge 2
data3 = {
 "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
 "Exam_Score": [40,60,75,85,90,90,85,75,60,40]
}
df3 = pd.DataFrame(data3)
model3 = LinearRegression()
model3.fit(df3[["Hours_Studied"]], df3["Exam_Score"])
print(model3.score(df3[["Hours_Studied"]], df3["Exam_Score"]))
# Does the model perform well?
# No. R2 is basically 0, the scores go up and then down and a straight
# line can't follow that.
