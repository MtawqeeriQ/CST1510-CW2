"""
login_guard.py - one require_login() for every page, in its own file.

Imported by 02_protecting_a_page.py so the check lives in one place.
"""

import streamlit as st


def require_login():
    """Stop the rest of the page unless the user has logged in."""
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: go to the Home page and log in.")
        st.stop()
