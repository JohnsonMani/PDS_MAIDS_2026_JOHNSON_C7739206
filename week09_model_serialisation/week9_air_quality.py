# Exercise Task 2: Air Quality dataset
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LinearRegression
import pickle

dataframe = pd.read_csv('AirQualityUCI.csv', sep=';', decimal=',')
print(dataframe.head())

dataframe = dataframe.drop(columns=['Unnamed: 15', 'Unnamed: 16'])
dataframe = dataframe.dropna()
# -200 is used for missing values in this dataset
dataframe = dataframe[['PT08.S1(CO)', 'PT08.S2(NMHC)', 'T', 'RH', 'CO(GT)']]
dataframe = dataframe[(dataframe != -200).all(axis=1)]
print(dataframe.shape)

array = dataframe.values
X = array[:,0:4]
Y = array[:,4]
test_size = 0.33
seed = 7
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)
# Fit the model on training set
model = LinearRegression()
model.fit(X_train, Y_train)

# save the model to disk
filename = 'air_quality_model.sav'
pickle.dump(model, open(filename, 'wb'))

# load the model from disk
loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, Y_test)
print(result)
