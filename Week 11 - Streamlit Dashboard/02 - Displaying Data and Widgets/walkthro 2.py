import streamlit as st
import pandas as pd

devices = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

st.dataframe(devices)

flagged = int((devices["open_issues"] > 0).sum())
st.metric("Flagged devices", flagged)

if flagged == 0:
    st.success("All devices are clear.")
else:
    st.warning(f"{flagged} device(s) need attention.")

minimum = st.slider("Minimum open issues", 0, 50, 0)
above = devices[devices["open_issues"] >= minimum]
st.dataframe(above)

search = st.text_input("Name contains")

if search:
    shown = devices[
        devices["name"].str.contains(search, case=False, regex=False, na=False)
    ]
else:
    shown = devices

st.dataframe(shown)

# --- sales data for the chart (the notebook's section 5) ---
sales = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(sales["city"].unique())
picked = st.multiselect("Cities", cities, default=cities)
min_sales = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = sales[sales["city"].isin(picked) & (sales["sales"] >= min_sales)]

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.subheader("Total sales per city")
    st.bar_chart(filtered.groupby("city")["sales"].sum())

survey = pd.DataFrame({
    "severity": ["high", "low", "high", "medium"],
    "days_open": [3, 12, 1, 7],
})

severity = st.selectbox("Severity", ["all"] + sorted(survey["severity"].unique()))
limit = st.slider("Open for at least (days)", 0, 15, 0)

chosen = survey if severity == "all" else survey[survey["severity"] == severity]
matched = chosen[chosen["days_open"] >= limit]

st.metric("Rows matching both filters", len(matched))
st.dataframe(matched, hide_index=True)

# py -m streamlit run "Week 11 - Streamlit Dashboard/02 - Displaying Data and Widgets/walkthro 2.py"