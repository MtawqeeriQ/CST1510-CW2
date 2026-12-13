import streamlit as st

st.title("Repository Health")
st.write("Every repository, one page.")
st.write("Green means nothing needs you today.")

st.write("First line written")
st.write("Second line written")
st.write("Third line written")

# On the page they appear in exactly this order - the same order as the code.
st.caption("On the page they appear in exactly this order: First, Second, Third.")

threshold = st.slider("Threshold", 0, 100, 50)
st.write("The slider is at", threshold)

if "remaining" not in st.session_state:
    st.session_state.remaining = 10

if st.button("Take one away"):
    st.session_state.remaining -= 1

st.write("Remaining:", st.session_state.remaining)

if "clicks" not in st.session_state:
    st.session_state.clicks = 0

note = st.text_input("Note")

if st.button("Count a click"):
    st.session_state.clicks += 1

st.write("Clicks:", st.session_state.clicks)
st.write("Your note is still:", note)

#py -m streamlit run "Week 11 - Streamlit Dashboard/01 - Your First App/week 11.py"