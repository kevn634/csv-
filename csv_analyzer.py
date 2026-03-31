import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CSV Data Analyzer")

uploaded_file = st.file_uploader("sample.csv.csv", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Columns")
    st.write(df.columns)

    st.subheader("Statistics")
    st.write(df.describe())

    column = st.selectbox("Select column for chart", df.columns)

    fig, ax = plt.subplots()
    ax.hist(df[column].dropna())

    st.pyplot(fig)