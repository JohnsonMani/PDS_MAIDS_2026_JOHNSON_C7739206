# Tutorial: 2.2
# Case Study: Student Performance Analytics
import numpy as np

scores = np.array([
[55, 62, 71, 68],
[78, 85, 88, 90],
[45, 50, 48, 52],
[90, 92, 94, 96],
[60, 65, 70, 75]
])

#Task 1 - Understand the Data
print(scores.shape)
# 5 students, 4 assessments.

#Task 2 - Average Performance
print(scores.mean(axis=1))
print(scores.mean(axis=0))

#Task 3 - Pass / Fail Analysis
passed = (scores >= 40).all(axis=1)
print(passed)
print(passed.sum())
# Everyone passed, the lowest mark is 45.

#Task 4 - High Performers
student_avg = scores.mean(axis=1)
print(student_avg >= 70)
print(student_avg[student_avg >= 70])
# Rows 1 and 3, so the 2nd and 4th student.

#Task 5 - Normalisation
normalised = (scores - scores.min()) / (scores.max() - scores.min())
print(normalised)

#Task 6 - Data Filtering
mean_score = scores.mean()
print(mean_score)
print(scores[scores > mean_score])
print(len(scores[scores > mean_score]))

#Task 7 - Reflection
# Why is NumPy more suitable than Python lists here?
# The average per row and per column is one line each with axis.
# With lists I'd need a loop for each.

# Which task would be hardest without NumPy?
# Task 3. Checking every score of every student is a loop inside a loop.
