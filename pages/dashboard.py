
import streamlit as st
from datetime import datetime

# -------------------------------------------------
# PAGE CONFIG (MUST BE FIRST)
# -------------------------------------------------
st.set_page_config(page_title="Dashboard", layout="wide")

# -------------------------------------------------
# SESSION CHECK
# -------------------------------------------------
if not st.session_state.get("logged_in", False):
    st.warning("Please login to access dashboard")
    st.switch_page("login.py")

# -------------------------------------------------
# USER DATA
# -------------------------------------------------
user_name = st.session_state.get("user_name", "User")
user_role = st.session_state.get("user_role", "user")

# -------------------------------------------------
# INIT BOOK STORAGE
# -------------------------------------------------
if "books" not in st.session_state:
    st.session_state["books"] = []

books = st.session_state["books"]

# -------------------------------------------------
# SIDEBAR NAVIGATION
# -------------------------------------------------
st.sidebar.title("📚 Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Upload Book",
        "My Books",
        "Summaries",
        "Settings",
        "Help"
    ]
)

# Admin option
if user_role == "admin":
    st.sidebar.markdown("### 🔐 Admin")
    st.sidebar.button("Manage Users")

# Logout
if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("login.py")

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown(f"## 👋 Welcome, **{user_name}**!")
st.caption(f"Role: {user_role.capitalize()}")

st.divider()

# -------------------------------------------------
# DASHBOARD PAGE
# -------------------------------------------------
if page == "Dashboard":

    col1, col2, col3 = st.columns(3)

    col1.metric("📘 Books Uploaded", len(books))
    col2.metric("📝 Summaries Generated", len(books))
    col3.metric("⏰ Last Activity", "—")

    st.divider()

    st.subheader("🕒 Recent Activity")
    st.info("No activity yet. Upload your first book!")

    st.divider()

    st.subheader("⚡ Quick Actions")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("⬆ Upload New Book"):
            st.switch_page("pages/upload.py")

    with c2:
        if st.button("📄 View Summaries"):
            st.switch_page("pages/summaries.py")
# -------------------------------------------------
# UPLOAD BOOK
# -------------------------------------------------
elif page == "Upload Book":
    st.switch_page("pages/upload.py")

# -------------------------------------------------
# MY BOOKS
# -------------------------------------------------
elif page == "My Books":
    st.subheader("📚 My Books")

    if not books:
        st.info("No books uploaded yet")
    else:
        for book in books:
            title = book.get("title", "Untitled Book")
            summary = book.get("summary", "No summary generated yet.")

            st.markdown(f"### 📘 {title}")
            st.write(summary)
            st.divider()


# -------------------------------------------------
# SUMMARIES
# -------------------------------------------------
elif page == "Summaries":
    st.subheader("📝 Summaries")

    if not books:
        st.info("No summaries generated yet")
    else:
        for book in books:
            st.markdown(f"### 📄 {book.get('filename', 'Untitled Book')}")

            st.write(book["summary"])
            st.divider()

# -------------------------------------------------
# SETTINGS
# -------------------------------------------------
elif page == "Settings":
    st.subheader("⚙ Settings")
    st.write("User preferences coming soon")

# -------------------------------------------------
# HELP
# -------------------------------------------------
elif page == "Help":
    st.subheader("❓ Help & Documentation")
    st.markdown("""
    **How to use the app**
    1. Upload a book  
    2. Extract text  
    3. Generate summary  
    """)
