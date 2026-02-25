import streamlit as st
from agent import run_agent


st.title("Pharma Decision Intelligence Agent")

st.write(
    "Ask a business question like: "
    "'Which SKUs should we push next month in Delhi NCR?'"
)

# Inputs
question = st.text_input("Business Question")
region = st.selectbox("Region", ["Delhi NCR"])

# Run agent
if st.button("Run Analysis"):
        result = run_agent(question, region)
        st.write(result)
else:
    st.warning("Please enter a question.")