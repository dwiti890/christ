import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello everyone")
st.title("thi is my first app")
st.write("hello world")
data1=pd.DataFrame({
    "Emp_ID":[101,102,103,104],
    "Emp_Name":["A","B","C","D"],
})
st.write(data1)
data2=pd.DataFrame(np.random.randn(25,3),columns=["a","b","c"])
st.line_chart(data2)

