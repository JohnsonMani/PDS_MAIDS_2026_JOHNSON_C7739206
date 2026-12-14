# Project: Financial Fraud Detection (Case Study 1)
# Importing libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix

# function to save a plot in the figures folder and show it
def save_plot(title, name):
    plt.title(title)
    plt.tight_layout()
    plt.savefig('figures/' + name)
    plt.show()

# function to print the scores of a model
def show_scores(name, y_true, y_predicted):
    print(name)
    print("Accuracy: %.3f" % accuracy_score(y_true, y_predicted))
    print("Precision: %.3f" % precision_score(y_true, y_predicted))
    print("Recall: %.3f" % recall_score(y_true, y_predicted))
    print("F1 score: %.3f" % f1_score(y_true, y_predicted))

# 1. Read the dataset
df = pd.read_csv("Financial_Transactions.csv")
print(df.head())
print(df.shape)
print(df.info())
print(df.describe())

# 2. Data preprocessing / cleaning
#check missing values and duplicates
print(df.isna().sum())
print(df.duplicated().sum())

# a balance can't be negative, so these are wrong data
balance_columns = ['oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest']
print((df[balance_columns] < 0).sum())
for col in balance_columns:
    df.loc[df[col] < 0, col] = np.nan

# type is empty in some rows, I keep them as UNKNOWN
df['type'] = df['type'].fillna('UNKNOWN')

# step is the hour number of the month (1 to 743), I change it to the hour of the day
df['hour'] = df['step'] % 24

# 3. Exploratory data analysis and statistical summary
print(df['isFraud'].value_counts())
print(df['isFraud'].mean())

# measures of central tendency for amount
print(df.groupby('isFraud')['amount'].mean())
print(df.groupby('isFraud')['amount'].median())
print(df.groupby('isFraud')['amount'].std())
print(df.groupby('isFraud')['amount'].skew())

# fraud by transaction type
print(df.groupby('type')['isFraud'].agg(['count', 'sum', 'mean']))

# fraud by hour of the day
print(df.groupby('hour')['isFraud'].agg(['count', 'sum', 'mean']))

# how often the amount is the same as the whole balance of the sender
df['amount_is_balance'] = df['amount'] == df['oldbalanceOrg']
known = df.dropna(subset=['amount', 'oldbalanceOrg'])
print(known.groupby('isFraud')['amount_is_balance'].mean())

#Plot fraud by type
plt.figure(figsize=(8, 5))
sns.countplot(x='type', hue='isFraud', data=df)
save_plot('Transactions by type', 'fraud_by_type.png')

#Plot amount by fraud (log scale because amount is very skewed)
df['log_amount'] = np.log10(df['amount'] + 1)
plt.figure(figsize=(8, 5))
sns.boxplot(x='isFraud', y='log_amount', data=df)
save_plot('Amount by class', 'amount_by_class.png')

#Plot fraud rate by hour
fraud_by_hour = df.groupby('hour')['isFraud'].mean()
plt.figure(figsize=(8, 5))
plt.plot(fraud_by_hour.index, fraud_by_hour.values, marker='o')
plt.xlabel('Hour of day')
plt.ylabel('Fraud rate')
save_plot('Fraud rate by hour of day', 'fraud_rate_by_hour.png')

#Heatmap of correlation
correlation_matrix = df[['amount', 'hour', 'oldbalanceOrg', 'newbalanceOrig',
                         'oldbalanceDest', 'newbalanceDest', 'isFraud']].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
save_plot('Correlation', 'correlation_heatmap.png')

# 4. Model building
# I left the balance columns out. The case study says the fraud
# transactions were nullified and to look at the non balance columns.
# Also amount == oldbalanceOrg in 96% of the fraud rows and never in the
# normal ones, so the model would just learn that.
# Features: amount, hour, type.

#X-Independent variables
X = df[['amount', 'hour', 'type']]
X = pd.get_dummies(X, columns=['type'])
#y-dependent or target variable
y = df['isFraud']

#Splitting the dataset into training and testing set
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(X_train.shape)
print(X_test.shape)

# replace the empty amounts with the median of the training set
x = X_train['amount'].median()
X_train['amount'] = X_train['amount'].fillna(x)
X_test['amount'] = X_test['amount'].fillna(x)
print("Median amount used for empty values:", x)

# Model 1 - Logistic Regression (needs scaled data)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model_lr = LogisticRegression(solver='lbfgs', max_iter=1000)
model_lr.fit(X_train_scaled, y_train)
y_pred_lr = model_lr.predict(X_test_scaled)

# Model 2 - Random Forest
# max_depth and min_samples_leaf stop the trees from memorising the training rows
model = RandomForestClassifier(n_estimators=200, max_depth=10, min_samples_leaf=5, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# 5. Checking the accuracy
show_scores("Logistic Regression", y_test, y_pred_lr)
show_scores("Random Forest", y_test, y_pred)
print("Accuracy on training set: %.3f" % model.score(X_train, y_train))

#Confusion matrix of the random forest
cm = confusion_matrix(y_test, y_pred)
print(cm)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt="d", cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
save_plot('Confusion matrix', 'confusion_matrix.png')

#Feature importance
importance = pd.Series(model.feature_importances_, index=X_train.columns)
print(importance.sort_values(ascending=False))
plt.figure(figsize=(8, 5))
importance.sort_values().plot(kind='barh')
save_plot('Feature importance', 'feature_importance.png')

# only to compare: the same model with the balance columns added
X_bal = pd.get_dummies(df[['amount', 'hour', 'type'] + balance_columns], columns=['type'])
Xb_train, Xb_test, yb_train, yb_test = train_test_split(X_bal, y, test_size=0.2, random_state=42, stratify=y)
Xb_test = Xb_test.fillna(Xb_train.median())
Xb_train = Xb_train.fillna(Xb_train.median())
model_bal = RandomForestClassifier(n_estimators=200, max_depth=10, min_samples_leaf=5, random_state=42)
model_bal.fit(Xb_train, yb_train)
print("Random Forest with balance columns")
print("F1 score: %.3f" % f1_score(yb_test, model_bal.predict(Xb_test)))

# 6. Save the model for the GUI
# save the model to disk
filename = 'fraud_model.sav'
pickle.dump(model, open(filename, 'wb'))

# load the model from disk
loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, y_test)
print(result)

# a small file to try the multiple transactions tab of the GUI
df[['step', 'type', 'amount']].sample(20, random_state=1).to_csv('sample_transactions.csv', index=False)
