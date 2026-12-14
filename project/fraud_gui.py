# Project: GUI for the fraud detection model using Gradio
import pandas as pd
import gradio as gr
import pickle

# load the model from disk (run fraud_detection.py first)
filename = 'fraud_model.sav'
model = pickle.load(open(filename, 'rb'))

# the columns the model was trained on
columns = model.feature_names_in_
print(columns)

#create a function for a single transaction
def fraud(Type, Amount, Hour):
    x = pd.DataFrame({'amount': [Amount], 'hour': [Hour], 'type': [Type]})
    x = pd.get_dummies(x, columns=['type'])
    x = x.reindex(columns=columns, fill_value=0)
    prediction = model.predict(x)[0]
    probability = model.predict_proba(x)[0][1]
    if prediction == 1:
        return "Fraud (probability %.2f)" % probability
    else:
        return "Not fraud (probability %.2f)" % probability

#create a function for multiple transactions in a csv file
def fraud_file(file):
    data = pd.read_csv(file)
    data['type'] = data['type'].fillna('UNKNOWN')
    data['hour'] = data['step'] % 24
    data['amount'] = data['amount'].fillna(data['amount'].median())
    x = pd.get_dummies(data[['amount', 'hour', 'type']], columns=['type'])
    x = x.reindex(columns=columns, fill_value=0)
    result = data[['step', 'type', 'amount']].copy()
    result['prediction'] = model.predict(x)
    result['probability'] = model.predict_proba(x)[:, 1].round(2)
    return result

app1 = gr.Interface(fn=fraud,
inputs=[gr.Dropdown(['CASH_IN', 'CASH_OUT', 'DEBIT', 'PAYMENT', 'TRANSFER'], label='Type'),
        gr.Number(label='Amount'),
        gr.Slider(0, 23, step=1, label='Hour of day')],
outputs=gr.Textbox(label='Prediction'),description="This is a fraud detection model")

app2 = gr.Interface(fn=fraud_file,
inputs=gr.File(label='CSV file with step, type and amount columns'),
outputs=gr.Dataframe(label='Predictions'),description="Upload a csv file to predict many transactions")

app = gr.TabbedInterface([app1, app2], ["Single transaction", "Multiple transactions"])
app.launch()
