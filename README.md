# Programming for Data Science - Portfolio

**Module:** COMP782 Programming for Data Science, Leeds Beckett University, 2026/27
**Assessment 1:** Guided Programming Skills Portfolio
**Student:** Johnson (Student ID: C7739206)

This repository has my weekly practical tutorials and my final project,
**Financial Fraud Detection**.

## Contents

- [Repository structure](#repository-structure)
- [How to run](#how-to-run)
- [Weekly practical work](#weekly-practical-work)
- [Project: Financial Fraud Detection](#project-financial-fraud-detection)
- [References](#references)

## Repository structure

```
week01_code_quality/             code quality, PEP 8, first look at a dataset
week02_numpy/                    NumPy arrays
week03_pandas/                   pandas selection, filtering, groupby
week04_descriptive_statistics/   mean, median, mode, skewness, normal distribution, correlation
week06_file_handling/            reading and writing files, csv, excel, json
week07_cleaning_visualisation/   data cleaning, matplotlib and seaborn plots
week08_linear_regression/        linear regression
week09_model_serialisation/      saving and loading a model with pickle
week10_gradio_gui/               GUI for a model with Gradio
project/                         final project
```

Week 5 was reading week so there is no folder for it.

## How to run

Install the packages:

```
pip install -r requirements.txt
```

Each script is run from inside its own folder, because the data files are in the same folder:

```
cd week03_pandas
python week3_pandas_tutorial.py
```

## Weekly practical work

| Week | Topic | Files |
|------|-------|-------|
| 1 | Code quality and built-in datasets | [code_quality.py](week01_code_quality/code_quality.py), [week1_partB_builtin_data.py](week01_code_quality/week1_partB_builtin_data.py) |
| 2 | NumPy | [Week2.py](week02_numpy/Week2.py), [week2_case_study.py](week02_numpy/week2_case_study.py) |
| 3 | pandas | [week3_pandas_tutorial.py](week03_pandas/week3_pandas_tutorial.py), [week3_titanic_case_study.py](week03_pandas/week3_titanic_case_study.py) |
| 4 | Measures of central tendency | [week4_tutorial.py](week04_descriptive_statistics/week4_tutorial.py), [week4_exercise.py](week04_descriptive_statistics/week4_exercise.py) |
| 5 | Reading week | |
| 6 | Data input and output | [week6_read_write_files.py](week06_file_handling/week6_read_write_files.py), [week6_data_io.py](week06_file_handling/week6_data_io.py) |
| 7 | Data cleaning and visualisation | [PDS_Week7.py](week07_cleaning_visualisation/PDS_Week7.py), [week7_data_visualisation.py](week07_cleaning_visualisation/week7_data_visualisation.py) |
| 8 | Linear regression | [Week_8_Linear regression.py](<week08_linear_regression/Week_8_Linear regression.py>), [week8_salary_exercise.py](week08_linear_regression/week8_salary_exercise.py), [week8_case_study.py](week08_linear_regression/week8_case_study.py) |
| 9 | Model pickling | [week9_pickle.py](week09_model_serialisation/week9_pickle.py), [week9_air_quality.py](week09_model_serialisation/week9_air_quality.py) |
| 10 | Gradio GUI | [week10_gradio.py](week10_gradio_gui/week10_gradio.py) |

The questions in the tutorial sheets are answered as comments in the scripts.

## Project: Financial Fraud Detection

**Title:** Financial Fraud Detection in Mobile Money Transactions
**Folder:** [project/](project/)

### Problem

The dataset has mobile money transactions, and some of them are fraud. I wanted a model that
can tell if a transaction is fraud or not, and a small GUI to try it.

### Dataset

[Financial_Transactions.csv](project/Financial_Transactions.csv) is the Case Study 1 dataset
(PaySim). It has 24,192 rows and 11 columns. The target column is `isFraud`. About 34% of
the rows are fraud.

### Files

| File | What it does |
|------|--------------|
| [fraud_detection.py](project/fraud_detection.py) | cleaning, analysis, plots, model building, accuracy and saving the model |
| [fraud_gui.py](project/fraud_gui.py) | Gradio GUI for a single transaction and for a csv file |
| [sample_transactions.csv](project/sample_transactions.csv) | small file to try the csv tab of the GUI |

To run the project:

```
cd project
python fraud_detection.py
python fraud_gui.py
```

`fraud_detection.py` saves the model as `fraud_model.sav`, so it has to be run before the GUI.

### Data cleaning

- `amount` and the four balance columns have 1,210 empty values each, and `type` has 58.
- There are 115 negative values in each balance column. A balance can't be negative, so I
  changed them to empty values.
- Empty amounts are replaced with the median of the training set. Empty types are kept as
  `UNKNOWN`.
- `step` is the hour number in the month, so I changed it to the hour of the day.

### What I found in the data

- Fraud is only in `TRANSFER` (75.8% are fraud) and `CASH_OUT` (42.1%). There is no fraud in
  `PAYMENT`, `CASH_IN` and `DEBIT`. In the 58 rows with an empty type, 24 are fraud.
- Fraud amounts are bigger. The median amount is about 437,000 for fraud and about 78,000
  for normal transactions.
- At night most of the transactions are fraud (99% at 05:00), and in the evening it is the
  lowest (18% at 19:00). The number of frauds is about the same in every hour, but there
  are far fewer normal transactions at night.

![Fraud by type](project/figures/fraud_by_type.png)
![Fraud rate by hour](project/figures/fraud_rate_by_hour.png)

### Features

I used `amount`, `hour` and `type`. I didn't use the balance columns. The case study says
that the fraud transactions were nullified and the non-balance columns are the important
ones. Also in the data the amount is the same as the whole balance of the sender in 96.2% of
the fraud rows and in 0% of the normal rows, so with the balance columns the model would
just learn that one rule.

### Results

The data was split into 19,353 rows for training and 4,839 rows for testing.

| Model | Accuracy | Precision | Recall | F1 score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.845 | 0.798 | 0.726 | 0.760 |
| **Random Forest** | **0.877** | **0.829** | **0.802** | **0.815** |

- The Random Forest is the final model. It gets 0.888 on the training set and 0.877 on the
  test set, so it isn't overfitting.
- The most important features are amount (0.31), hour (0.27) and the transfer type (0.20).
- For comparison I also trained the Random Forest with the balance columns. The F1 score
  went up to 0.961, which shows how much the balance columns give the answer away.

![Confusion matrix](project/figures/confusion_matrix.png)
![Feature importance](project/figures/feature_importance.png)

### GUI

The saved model is loaded in a Gradio app with two tabs, one for a single transaction and
one for a csv file with many transactions.

![GUI single transaction](project/figures/gui_single.png)
![GUI multiple transactions](project/figures/gui_batch.png)

### Outcome

The Random Forest finds about 80% of the fraud transactions, and about 83% of what it marks
as fraud really is fraud. It beats Logistic Regression on every score.

### Limitations

- The data is synthetic and 34% of it is fraud. In real life fraud is much less common.
- The model leans on the hour of the day a lot. That pattern comes from the simulator and
  real customers may not behave the same way.

## References

- Lopez-Rojas, E. A., Elmir, A. and Axelsson, S. (2016) PaySim: A financial mobile money
  simulator for fraud detection.
- scikit-learn documentation: https://scikit-learn.org
- Gradio documentation: https://www.gradio.app
- UCI Air Quality dataset: https://archive.ics.uci.edu/dataset/360/air+quality
- PEP 8 Style Guide for Python Code: https://peps.python.org/pep-0008/
- Weekly tutorial sheets and datasets, COMP782 Programming for Data Science.
