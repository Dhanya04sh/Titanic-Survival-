import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Load cleaned Titanic dataset
df = pd.read_csv("../data/processed/titanic_cleaned.csv")

st.title("🚢 Titanic Survival Prediction System")
st.write("Filter passengers and view survival predictions")

# Sidebar filters
st.sidebar.header("Filter Options")

pclass = st.sidebar.selectbox("Passenger Class", [1, 2, 3])
gender = st.sidebar.selectbox("Gender", ["male", "female"])
age_range = st.sidebar.slider("Age Range", 0, 80, (20, 40))

# Apply filters
filtered_df = df[
    (df['Pclass'] == pclass) &
    (df['Sex'] == gender) &
    (df['Age'].between(age_range[0], age_range[1]))
]

st.subheader("Filtered Passenger Data")
st.dataframe(filtered_df)

st.write(f"Total passengers shown: {filtered_df.shape[0]}")
