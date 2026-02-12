import streamlit as st
import requests

st.title("📘 Book Summary Generator")

text = st.text_area("Paste book text")

length = st.selectbox("Summary Length", ["Short", "Medium", "Long"])

if st.button("Generate Summary"):
    with st.spinner("Generating summary..."):
        response = requests.post(
            "http://localhost:8000/summarize",
            params={"text": text}
        )
        st.success("Summary Generated")
        st.write(response.json()["summary"])
