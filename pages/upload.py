
import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="Upload Book", layout="wide")

# Session check
if not st.session_state.get("logged_in", False):
    st.warning("Please login first")
    st.switch_page("pages/login.py")

st.title("⬆ Upload Book")

uploaded_file = st.file_uploader(
    "Upload your book (PDF only)",
    type=["pdf"]
)

def simple_summary(text, max_lines=5):
    sentences = text.split(".")
    return ". ".join(sentences[:max_lines]) + "."

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    if not text.strip():
        st.error("Could not extract text from PDF")
        st.stop()

    summary = simple_summary(text)

    # Store data in session
    if "books" not in st.session_state:
        st.session_state.books = []

    st.session_state.books.append({
        "name": uploaded_file.name,
        "summary": summary
    })

    st.success("✅ Book uploaded & summarized successfully!")

    st.subheader("📄 Generated Summary")
    st.write(summary)
