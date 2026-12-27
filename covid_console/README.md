# COVID-19 Data Console

A small Streamlit app that shows COVID-19 data per country, charts it, and lets a logged-in user ask an AI questions about it.
Made for CST1510.

## Live app

**https://cst1510-covid-console.streamlit.app/**

Open the link above, choose **Register** on the login screen to make an account, then log in.
The Ask AI page needs an `AI_API_KEY` in the app's Streamlit Cloud secrets (it is not set on the public deployment, so that page shows a key-needed message).

**Data:** COVID-19 country totals from https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API (Week 8)
python load_data.py         # put it in the database (Week 10)
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it
(never upload that file). Run the tests with `python -m pytest`.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves `DATA/raw.csv` |
| `load_data.py` | copies the CSV into the database |
| `main.py`, `pages/` | the Streamlit app: login, Data, Dashboard, Manage, Ask AI |
| `app_model/db.py` | connects to the database |
| `app_model/schema.py` | creates the tables |
| `app_model/users.py` | password hashing, register, login, user SQL |
| `app_model/records.py` | read, search, add, edit and delete the data |
| `app_model/session.py` | remembers who is logged in |
| `app_model/ai.py` | asks the AI about the data |
| `tests/` | automatic checks |
