import bcrypt
import streamlit as st

with st.form("profile_form"):
    first_name = st.text_input("First name")
    team = st.text_input("Team")
    saved = st.form_submit_button("Save")

if saved:
    st.success(f"Saved {first_name} from {team}.")

# ---- Your turn 2: register through the form, then log in as them ----
st.info(
    "In examples/01_forms_and_session_state.py: run it, register 'sam' with the "
    "password 'correct horse' in the first form, then log in as 'sam' with the "
    "same password in the second form - the page then shows 'You are logged in.'"
)

# ---- Your turn 3: why st.rerun() straight after logged_in = True ----
st.write(
    "st.rerun() ends this run straight away and re-runs the script from the "
    "top, so the page is redrawn in its logged-in state now, not after the next "
    "click."
)

# ---- Your turn 4: the dashboard hidden, then shown ----
st.info(
    "In examples/02_protecting_a_page.py: logged out, the warning shows and "
    "st.stop() hides the dashboard. Click 'Log in (demo)' and the dashboard "
    "appears; click 'Log out (demo)' and it disappears again."
)

# ---- Your turn 5: one guard function for every page ----
# The guard lives in its own file, examples/login_guard.py, and every protected
# page imports it instead of repeating the check.
st.code(
    "import streamlit as st\n"
    "\n"
    "\n"
    "def require_login():\n"
    '    if not st.session_state.get("logged_in", False):\n'
    '        st.warning("Please log in first: go to the Home page and log in.")\n'
    "        st.stop()\n",
    language="python",
)
st.caption(
    "st.session_state.get('logged_in', False) instead of ['logged_in'], because "
    "on a first visit the key does not exist yet and the square brackets would "
    "raise KeyError."
)

st.subheader("Topic 3 Challenge")
if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# 1. A successful login hides both forms and shows the protected message.
if st.session_state.logged_in:
    st.success(f"Welcome, {st.session_state.username}.")
    st.write("This is the protected part of the page.")
    st.stop()

# 2. Otherwise: one tab per form.
register_tab, login_tab = st.tabs(["Register", "Log in"])

with register_tab:
    with st.form("register_form"):
        new_name = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        registered = st.form_submit_button("Register")
    if registered:
        if not new_name.strip() or len(new_password) < 8:
            st.error("A username and a password of 8+ characters are required.")
        elif new_name in st.session_state.users:
            st.error("That username is already taken.")
        else:
            st.session_state.users[new_name] = bcrypt.hashpw(new_password.encode(), bcrypt.gensalt())
            st.success("Registered. Log in on the other tab.")

with login_tab:
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")
    if submitted:
        stored = st.session_state.users.get(username)
        if stored is not None and bcrypt.checkpw(password.encode(), stored):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Wrong username or password.")

#py -m streamlit run "Week 11 - Streamlit Dashboard/03 - Wiring In Your Login/walkthro 3.py"