import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Real-Time Stock Sentiment Dashboard")

df = pd.read_csv("data/clean/merged/features.parquet")
st.line_chart(df[["close","sentiment"]])