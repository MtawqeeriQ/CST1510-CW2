"""
    py -m streamlit run "Week 11 - Streamlit Dashboard/04 - Layout, Caching and Deployment/walkthro 4.py"
"""

import time

import pandas as pd
import streamlit as st

# Your turn 2's answer, in the only place it can go: the very first Streamlit
# command in the file, before anything else runs.
st.set_page_config(page_title="My Repository Dashboard", layout="wide")

st.title("Topic 4 - Layout, Caching and Deployment")

# ---- Your turn 1: two st.metric() calls side by side -------------------
left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)

# ---- Section 1 example: sidebar, tabs and expander ---------------------
st.sidebar.selectbox("Region", ["UK", "EU", "US"])

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary")

with st.expander("Advanced"):
    st.write("Extra options")

# ---- Your turn 2: page title + st.bar_chart() of a number column --------
st.caption(
    "st.set_page_config(page_title=...) is the first Streamlit command in this "
    "file, above every other st. call - that is the only place it is allowed."
)

repos = pd.DataFrame(
    {"open_issues": [4, 1, 9]},
    index=["repo-a", "repo-b", "repo-c"],
)
st.bar_chart(repos["open_issues"])

# ---- Your turn 3: two identical buttons need a key= -------------------
st.caption(
    "Two st.button(\"Click me\") calls with no key= raise "
    "StreamlitDuplicateElementId ('There are multiple elements with the same "
    "auto-generated ID'). The commented pair below is that crash; uncomment it "
    "to see the error. The two live buttons are the fix: a different key each."
)
# st.button("Click me")          # <- the crash: same label, no key
# st.button("Click me")
st.button("Click me", key="click_left")
st.button("Click me", key="click_right")

# ---- Section 2 example: @st.cache_data avoids repeating slow work -------
@st.cache_data
def slow_load(n):
    time.sleep(1)   # pretend this is a real, slow load
    return pd.DataFrame({"x": range(n)})


df = slow_load(5)   # slow once, instant after, for this same n

# ---- Your turn 4: my own cached function ------------------------------
@st.cache_data
def slow_total(n):
    time.sleep(1)  # pretend this is a slow load
    return sum(range(n + 1))


started = time.perf_counter()
first = slow_total(10_000_000)
first_seconds = time.perf_counter() - started

started = time.perf_counter()
second = slow_total(10_000_000)  # same argument: the cached result comes back
second_seconds = time.perf_counter() - started

st.write(f"Total: {first}")
st.write(f"First call {first_seconds:.2f}s, second call {second_seconds:.6f}s")
st.caption("Only the first call is slow. Same n, so the cache answers it.")

# ---- Your turn 5: what my .streamlit/secrets.toml would contain --------
st.code(
    "# .streamlit/secrets.toml   (private - in .gitignore, never uploaded)\n"
    'AI_API_KEY = "paste-your-own-key-here"',
    language="toml",
)
st.caption(
    "Placeholder only: the real key is typed into the private copy on this "
    "computer, never into code or GitHub."
)

# ---- Your turn 6: requirements.txt for my own project -----------------
st.code(
    "requests\npandas\nbcrypt\nstreamlit\nopenai\npytest",
    language="text",
)
st.caption(
    "requests is used by fetch_data.py; pytest only by tests/test_project.py. "
    "Without this file a deployed app fails to start."
)

# ---- Your turn 7: add a third page to the multipage example ------------
st.caption(
    "examples/03_multipage_app/pages/2_Third_page.py was added next to "
    "1_Second_page.py. The menu lists app (Home), Second page, Third page in "
    "that order, and the visit counter is the same on all three pages."
)

# ---- Topic 4 Challenge ------------------------------------------------
st.subheader("Topic 4 Challenge")
st.write(
    "A page I already built this week, organised with st.columns() and a "
    "st.sidebar element, plus one @st.cache_data function for the slow load."
)


@st.cache_data
def load_repos():
    time.sleep(1)  # pretend this is a slow API call
    return pd.DataFrame(
        {
            "repo": ["repo-a", "repo-b", "repo-c", "repo-d"],
            "language": ["Python", "Python", "JavaScript", "Python"],
            "open_issues": [4, 1, 9, 6],
        }
    )


repos = load_repos()

language = st.sidebar.selectbox(
    "Language", ["all"] + sorted(repos["language"].unique())
)
shown = repos if language == "all" else repos[repos["language"] == language]

left, right = st.columns(2)
left.metric("Repositories", len(shown))
right.metric("Open issues", int(shown["open_issues"].sum()))

st.bar_chart(shown.set_index("repo")["open_issues"])
