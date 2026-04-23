import streamlit as st
import pandas as pd
import numpy as np

st.title("Reliance Trend Predictor")

ma5 = st.number_input("5-Day Moving Average")
ma10 = st.number_input("10-Day Moving Average")
ret = st.number_input("Return")
vol = st.number_input("Volatility")
rng = st.number_input("Range")

if st.button("Predict"):
    score = (ma5 - ma10) + ret - vol + (rng*0.01)

    if score > 0:
        st.success("Predicted Trend: Bullish")
    else:
        st.error("Predicted Trend: Bearish")