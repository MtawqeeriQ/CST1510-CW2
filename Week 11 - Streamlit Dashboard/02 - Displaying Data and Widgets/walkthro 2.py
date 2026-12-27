import streamlit as st
import pandas as pd

devices = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

# Your turn: build a small DataFrame and show it with st.dataframe()
st.dataframe(devices)

# Section 1 example: st.table is static, st.metric can show a delta
st.table(devices.head(2))
st.metric("Devices online", 11, delta=-1)

# Section 2 example: colour-coded status messages
st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")

# Your turn: metric for flagged rows, then the right status message
flagged = int((devices["open_issues"] > 0).sum())
st.metric("Flagged devices", flagged)

if flagged == 0:
    st.success("All devices are clear.")
else:
    st.warning(f"{flagged} device(s) need attention.")

# Section 3 example (fixed): selectbox options built from the data.
# The notebook cell raised KeyError: 'type' because `df` had been overwritten
# by a later cell without a "type" column. Use a DataFrame that has the column.
type_df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
    "type": ["router", "switch", "access point", "router"],
    "open_issues": [12, 3, 0, 45],
})

options = ["all"] + sorted(type_df["type"].unique())
chosen = st.selectbox("Type", options)

filtered_by_type = type_df if chosen == "all" else type_df[type_df["type"] == chosen]
st.dataframe(filtered_by_type)

# Your turn: slider filters the DataFrame to rows above a chosen threshold
minimum = st.slider("Minimum open issues", 0, 50, 0)
above = devices[devices["open_issues"] >= minimum]
st.dataframe(above)

# Section 4 example: a checkbox toggles what is shown
show_only_flagged = st.checkbox("Show only flagged")
st.dataframe(devices[devices["open_issues"] > 0] if show_only_flagged else devices)

# Your turn: text input filters rows by name, case-insensitively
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
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])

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