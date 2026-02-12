# frontend/auth.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
from backend.auth import register_user_backend, login_user_backend

# -------------------------
# Session helpers
# -------------------------
def is_logged_in():
    return st.session_state.get("logged_in", False)

def get_current_user():
    return st.session_state.get("user", None)

def logout():
    # Clear all session keys we used
    for k in ["logged_in", "user", "user_id", "user_name", "user_email", "user_role", "page"]:
        if k in st.session_state:
            del st.session_state[k]
    st.success("Logged out successfully.")
    st.session_state["page"] = "login"


# ---------------------------------------
# REGISTRATION PAGE
# ---------------------------------------
def registration_page():
    st.title("Create Account")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    if st.button("Register"):
        with st.spinner("Creating account..."):
            result = register_user_backend(name, email, password, confirm_password)

            if result.get("success"):
                st.success("Account created! Please login.")
                # Optionally take them to login page
                st.session_state["page"] = "login"
            else:
                st.error(result.get("message"))

    st.write("Already have an account?")
    if st.button("Go to Login"):
        st.session_state["page"] = "login"


# ---------------------------------------
# LOGIN PAGE
# ---------------------------------------
def login_page():
    st.title("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        with st.spinner("Signing in..."):
            result = login_user_backend(email, password)

            if result.get("success"):
                st.success("Login successful!")
                user = result.get("user", {})
                # Save session fields required by Task 4
                st.session_state["logged_in"] = True
                st.session_state["user"] = user
                st.session_state["user_id"] = user.get("user_id")
                st.session_state["user_name"] = user.get("name")
                st.session_state["user_email"] = user.get("email")
                st.session_state["user_role"] = user.get("role", "user")
                st.session_state["page"] = "dashboard"  # or whatever page you use
            else:
                st.error(result.get("message"))

    if st.button("Go to Register"):
        st.session_state["page"] = "register"


# ---------------------------------------
# ROUTING + Quick logout button if logged in
# ---------------------------------------
def auth_router():
    if "page" not in st.session_state:
        st.session_state["page"] = "login"

    # Optional header with logout if logged in
    if is_logged_in():
        col1, col2 = st.columns([8,1])
        with col2:
            if st.button("Logout"):
                logout()

    if st.session_state["page"] == "login":
        login_page()
    elif st.session_state["page"] == "register":
        registration_page()
    else:
        # fallback to login
        st.session_state["page"] = "login"
        login_page()


if __name__ == "__main__":
    auth_router()
