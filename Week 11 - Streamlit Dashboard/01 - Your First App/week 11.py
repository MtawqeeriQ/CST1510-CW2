import streamlit as st

# Section 1 example: st.title and st.write
st.title("Ops Console")
st.write("This app monitors real repository data.")

# Your turn 1: own title and two st.write() calls
st.title("Repository Health")
st.write("Every repository, one page.")
st.write("Green means nothing needs you today.")

# Section 2 example: each st.write() adds one element, top to bottom
st.write("This line...")
st.write("...comes after the one above, exactly like the code.")

# Your turn 2: three st.write() calls appear in the order written
st.write("First line written")
st.write("Second line written")
st.write("Third line written")

# On the page they appear in exactly this order - the same order as the code.
st.caption("On the page they appear in exactly this order: First, Second, Third.")

# Section 3 example: a widget reruns the whole script
name = st.text_input("Your name")
if st.button("Scan now"):
    st.write("Scanning...")

# Your turn 3: add a slider and write its value
threshold = st.slider("Threshold", 0, 100, 50)
st.write("The slider is at", threshold)

# Section 4 example: a plain counter kept in session_state
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total:", st.session_state.count)

# Your turn 4: a second counter that decreases, with its own key
if "remaining" not in st.session_state:
    st.session_state.remaining = 10

if st.button("Take one away"):
    st.session_state.remaining -= 1

st.write("Remaining:", st.session_state.remaining)

# Topic 1 Challenge: text input, button and a session_state counter
if "clicks" not in st.session_state:
    st.session_state.clicks = 0

note = st.text_input("Note")

if st.button("Count a click"):
    st.session_state.clicks += 1

st.write("Clicks:", st.session_state.clicks)
st.write("Your note is still:", note)

#py -m streamlit run "Week 11 - Streamlit Dashboard/01 - Your First App/week 11.py"