
import streamlit as st
import requests

st.set_page_config(page_title="Smart Book Summarizer", layout="wide")

st.title("📚 Smart Book Summarization App")

backend_url = "http://127.0.0.1:8000"

st.subheader("Choose Study Mode")
mode = st.radio(
    "Select mode",
    ["quick", "detailed", "exam"]
)

text = st.text_area("Paste text from book", height=200)

if st.button("Generate Summary"):
    res = requests.post(
        f"{backend_url}/summaries/generate",
        json={"mode": mode, "text": text}
    )
    if res.status_code == 200:
        st.success("Summary Generated")
        st.write(res.json()["summary"])
    else:
        st.error("Error generating summary")

