import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Statistik analiz platforması")
file = st.file_uploader("Excel faylını yükləyin", type=["xlsx"])
if file is not None:
    df = pd.read_excel(file)
    st.dataframe(df)
    st.write(df.describe(include="all"))
    st.write(df.isna().sum())
cols = df.select_dtypes(include="number").columns
    if len(cols) > 0:
        column = st.selectbox("Ədədi sütun", cols)
        fig, ax = plt.subplots()
        ax.hist(df[column].dropna(), bins=15, edgecolor="black")
        ax.set_xlabel(column)
        ax.set_ylabel("Tezlik")
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("Ədədi sütun yoxdur.")

