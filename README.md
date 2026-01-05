# 🚢 Titanic Survival Prediction

## 📌 Project Overview

This project predicts whether a passenger survived the Titanic disaster using machine learning techniques.
It includes data cleaning, exploratory data analysis, model building, and an interactive Streamlit web application
that allows users to filter passengers based on their preferences.

## 🎯 Objective

To build a machine learning model that predicts passenger survival based on features such as age, gender, passenger class, fare, and family size.

## 📊 Dataset

The Titanic dataset was obtained from Kaggle:
https://www.kaggle.com/c/titanic

## 🧹 Data Cleaning & Feature Engineering

- Handled missing values using median and mode imputation.
- Dropped irrelevant features such as Cabin and Ticket.
- Created new features:
  - FamilySize
  - Title (extracted from passenger name)

## 📈 Exploratory Data Analysis (EDA)

Key insights:

- Female passengers had higher survival rates.
- First-class passengers had better survival chances.
- Passengers with small families survived more.
- Younger passengers showed higher survival probability.

Visualizations are available in the notebooks folder.

## 🤖 Model Building

- Algorithm used: Random Forest Classifier
- Performance:
  - Accuracy ~80–85%
  - Balanced precision and recall

## 🖥️ Streamlit Application

An interactive Streamlit app was developed to:

- Filter passengers by class, gender, and age range
- Dynamically display filtered results

### Run the app:

```bash
streamlit run app.py
```
Note: Kafka-based real-time streaming is documented as an optional scalable extension and not implemented in this version.
