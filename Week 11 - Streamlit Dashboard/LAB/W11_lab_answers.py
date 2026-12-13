"""
Week 11 - Lab - my answers to the six steps and their exercises
================================================================

The finished lab app is the project itself, in the repo root:

    main.py                 home page: Log in / Register
    app_model/session.py    init_session(), log_in(), log_out(), require_login()
    pages/1_Data.py         see, search, sort, filter
    pages/2_Dashboard.py    numbers and charts
    pages/3_Manage.py       add, edit, delete

Run the real app from the repo root:
    py -m streamlit run main.py

Run this answers page:
    py -m streamlit run "Week 11 - Streamlit Dashboard/LAB/W11_lab_answers.py"
"""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Week 11 Lab answers", layout="wide")

st.title("Week 11 Lab - steps 1 to 6")
st.write(
    "The lab's real app is the project in the repo root (`main.py` plus "
    "`pages/`). This page is the written answers and the exercises."
)

# =====================================================================
# STEP 1 - the practice app, plus the exercise's metric
# =====================================================================
st.header("Step 1 - your first Streamlit app")
st.write(
    "The practice file is `practice/practice_app.py`. The exercise was: change "
    "the title, add `st.metric(\"Doubled\", amount * 2)`, save, and click Rerun."
)

name = st.text_input("What is your name?")
amount = st.slider("Pick a number", 0, 100, 50)

st.metric("Doubled", amount * 2)

if name:
    st.write(f"Hello {name}! Your number doubled is {amount * 2}.")

table = pd.DataFrame({"x": range(10), "y": [i * amount for i in range(10)]})
st.line_chart(table, x="x", y="y")

# =====================================================================
# STEP 2 - session_state, forms, and the F5 question
# =====================================================================
st.header("Step 2 - remember things, and use forms")
st.write(
    "The practice file is `practice/practice_state.py`. The exercise was: click "
    "the button three times, then refresh the browser with F5."
)

if "clicks" not in st.session_state:
    st.session_state["clicks"] = 0

if st.button("Click me"):
    st.session_state["clicks"] += 1

st.write("Clicks so far:", st.session_state["clicks"])

with st.form("hello_form"):
    word = st.text_input("Say a word")
    sent = st.form_submit_button("Send")

if sent:
    st.success(f"You said: {word}")

st.info(
    "After F5 the count goes back to 0. st.session_state belongs to one browser "
    "session, and refreshing the page starts a new session, so the value that "
    "was remembered is gone - it was never written to disk. Try it on this page: "
    "click three times, press F5, and the count is 0 again."
)

# =====================================================================
# STEP 3 - register and log in
# =====================================================================
st.header("Step 3 - register and log in")
st.write(
    "`app_model/session.py` holds init_session(), log_in(), log_out() and "
    "require_login(). `main.py` has `st.tabs([\"Log in\", \"Register\"])`, calls "
    "`register_user()` and `login_user()` from Week 10, calls `log_in(...)` "
    "after a good login, and contains no bcrypt and no SQL."
)

st.code(
    "def require_login():\n"
    '    """Put this at the top of every page that needs a login."""\n'
    "    init_session()\n"
    '    if not st.session_state["logged_in"]:\n'
    '        st.warning("Please log in first: go to the Home page.")\n'
    "        st.stop()\n"
    '    st.sidebar.write(f"Logged in as **{st.session_state[\'username\']}**")\n',
    language="python",
)

st.write("Tested by hand in the browser, all of these behave as asked:")
st.markdown(
    "- [x] register with two different passwords -> an error\n"
    "- [x] register with a 4-letter password -> an error\n"
    "- [x] register properly -> a green message\n"
    "- [x] register the same username again -> refused\n"
    "- [x] log in with the wrong password -> refused\n"
    "- [x] log in properly -> \"You are logged in as ...\"\n"
    "- [x] press Log out -> back to the forms"
)

# =====================================================================
# STEP 4 - pages/1_Data.py and its exercise
# =====================================================================
st.header("Step 4 - show your data on a page")
st.write(
    "`pages/1_Data.py` calls `require_login()` first, so opening it logged out "
    "stops the page. Then the search box, the sort controls and the caption of "
    "how many rows are showing. The exercise added one more widget - a slider "
    "that keeps only the rows inside a range of a number column:"
)

st.code(
    'number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]\n'
    "if not df.empty and number_columns:\n"
    '    chosen_number = st.selectbox("Filter a number column", number_columns)\n'
    "    low, high = float(df[chosen_number].min()), float(df[chosen_number].max())\n"
    "    if low < high:\n"
    '        chosen_range = st.slider(f"{chosen_number} range", low, high, (low, high))\n'
    "        df = df[df[chosen_number].between(*chosen_range)]",
    language="python",
)
st.caption(
    "That block sits after the search and before the sort, so the sort always "
    "sorts what is actually left."
)

# =====================================================================
# STEP 5 - pages/2_Dashboard.py and its exercise
# =====================================================================
st.header("Step 5 - the dashboard")
st.write(
    "The sidebar picks the text column to group by and the number column to "
    "measure, so the page works with any data. The exercise was to pick a "
    "question about my own data and make the page answer it:"
)

st.code(
    '"""\n'
    "pages/2_Dashboard.py - Week 11: numbers and charts about the data.\n"
    "\n"
    "The question this page answers: which place has the most earthquakes, and "
    "which\n"
    "place has the strongest average magnitude?\n"
    '"""\n'
    "\n"
    'busiest = df[category].value_counts().idxmax()\n'
    'strongest = df.groupby(category)[value].mean().idxmax()\n'
    'st.caption(f"Most rows: **{busiest}**. Highest average {value}: '
    '**{strongest}**.")',
    language="python",
)

# =====================================================================
# STEP 6 - pages/3_Manage.py
# =====================================================================
st.header("Step 6 - add, edit and delete")
st.write(
    "`pages/3_Manage.py` has three tabs - Add a row, Edit a value, Delete a row - "
    "each calling add_record(), update_record() or delete_record() with the "
    "row_id shown on the Data page. One input is built per column, a number box "
    "or a text box to match the column, and the delete button stays disabled "
    "until the confirm box is ticked."
)
st.write(
    "Tested by adding a row, finding it on the Data page, editing one of its "
    "values, then deleting it."
)
