

import streamlit as st

# ---------------------------------
# PAGE CONFIG (MUST BE FIRST)
# ---------------------------------
st.set_page_config(
    page_title="Book Summarization",
    layout="centered"
)

# ---------------------------------
# APP TITLE (BEFORE LOGIN)
# ---------------------------------
st.markdown(
    """
    <h1 style="text-align:center;">📚 Book Summarization</h1>
    <p style="text-align:center; color:gray;">
        Upload books • Generate summaries • Read smarter
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# ---------------------------------
# LOGIN FORM
# ---------------------------------
st.subheader("🔐 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if email and password:
        # Mock authentication (for now)
        st.session_state["logged_in"] = True
        st.session_state["user_name"] = email.split("@")[0].capitalize()
        st.session_state["user_role"] = "user"

        st.success("Login successful!")
        st.switch_page("pages/dashboard.py")
    else:
        st.error("Please enter email and password")
