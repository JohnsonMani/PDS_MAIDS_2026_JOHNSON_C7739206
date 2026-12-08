# Week 10 : Machine learning model serialization and deserialization(pickle)
# Save Model Using Pickle
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
import pickle

dataframe = pd.read_csv('diabetes(1).csv')
array = dataframe.values
X = array[:,0:8]
Y = array[:,8]
test_size = 0.33
seed = 7
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)
# Fit the model on training set
model = LogisticRegression(solver='lbfgs', max_iter=1000
)
model.fit(X_train, Y_train)

# save the model to disk
filename = 'finalized_model.sav'
pickle.dump(model, open(filename, 'wb'))

# load the model from disk
loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, Y_test)
print(result)

# Exercise Task1:
# A clinic app. I get finalized_model.sav from the data scientist, load it
# when the app starts, and the nurse types in the 8 values to get a
# prediction. I don't need the training data, only the file.
