import streamlit as st

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(page_title="Summaries", layout="wide")

# -----------------------------------
# LOGIN CHECK
# -----------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login first")
    st.switch_page("pages/login.py")

# -----------------------------------
# PAGE TITLE
# -----------------------------------
st.title("📝 Book Summaries")
st.divider()

# -----------------------------------
# LOAD BOOKS
# -----------------------------------
books = st.session_state.get("books", [])

# -----------------------------------
# DISPLAY SUMMARIES
# -----------------------------------
if not books:
    st.info("No summaries available yet. Upload a book to generate one.")
else:
    for i, book in enumerate(books, start=1):

        # Safe title handling
        title = book.get("title") or book.get("filename") or f"Book {i}"
        summary = book.get("summary", "Summary not available")

        st.subheader(f"{i}. 📘 {title}")
        st.write(summary)
        st.divider()
