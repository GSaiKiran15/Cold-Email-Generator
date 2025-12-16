import streamlit as st

st.title("📧 Cold Mail Generator")
url_input = st.text_input("Enter a URL:", value="https://nike.wd1.myworkdayjobs.com/en-US/nke/job/Beaverton-Oregon/Software-Engineer-I_R-74179")
submit_button = st.button("Submit")

if submit_button:
    st.code("Hello Hiring Manager, I am from AtliQ", language='markdown')
    