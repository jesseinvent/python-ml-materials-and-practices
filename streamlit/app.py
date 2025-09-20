import streamlit as st
import pandas as pd
import numpy as np


## Title of the application
st.title("Hello world")

st.write("Simple test")

## Create a DF
df = pd.DataFrame({
    'first column': [1,2,3,4],
    'second column': [10, 20, 30, 40]
})


## Display DF
st.write("Dataframe")
st.write(df)

## Create line chart
chart_data=pd.DataFrame(
    np.random.randn(20,3), columns=['a', 'b', 'c']
)

st.line_chart(chart_data)