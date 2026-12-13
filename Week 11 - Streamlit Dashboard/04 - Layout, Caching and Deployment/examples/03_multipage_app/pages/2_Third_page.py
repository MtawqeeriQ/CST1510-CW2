"""
pages/2_Third_page.py - a third page. Same shared session_state as the other two.
"""

import streamlit as st

st.set_page_config(page_title="Third page")
st.title("Third page")
st.write("This page was added in the Topic 4 walkthrough.")
st.write("Visits counted on the home page:", st.session_state.get("visits", 0))
