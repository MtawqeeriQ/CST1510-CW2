# Quake Watch

A small Streamlit app that shows recent earthquake data: a signed-in user can search, chart and edit it,
and ask an AI assistant questions about it. Built for CST1510.

**Data:** live earthquakes from the US Geological Survey API — https://earthquake.usgs.gov/fdsnws/event/1/query

## Weeks and learning materials

This repository contains the work for Weeks 8 to 12 of CST1510. Each week has its own folder with walkthroughs, example scripts, a lab notebook and a demo project.

| Week | Folder | Learning materials | What I added to Quake Watch |
|---|---|---|---|
| Week 8 | `Week 08 - Pulling Real Data` | Calling a web API, reading files from the web, light regex, and functions vs classes. Includes walkthroughs, example scripts, `LAB/W08_Lab.ipynb` and a demo project. | Fetched USGS earthquake data with `requests`, tidied it with pandas and saved `DATA/raw.csv` (`fetch_data.py`). |
| Week 9 | `Week 09 - Hashing and Auth` | Why hashing is not encryption, bcrypt, register and login, and keeping secrets out of code with `.gitignore`. Includes concept slides, walkthroughs, examples, `LAB/W09_Lab.ipynb` and a demo project. | Added bcrypt password hashing and register/login functions (`auth.py`; later moved into `app_model/users.py`). |
| Week 10 | `Week 10 - SQL, Properly` | SQLite tables, inserting and querying, updating and deleting safely, moving real data in, and splitting code into a package. Includes walkthroughs, examples, `LAB/W10_SQL_Basics.ipynb`, `LAB/W10_Lab.ipynb` and a demo project. | Moved users and earthquake records into `DATA/app.db`, added `load_data.py`, and built the `app_model/` package with safe CRUD queries. |
| Week 11 | `Week 11 - Streamlit Dashboard` | First Streamlit app, widgets and data display, login with session state, and layout, caching and deployment. Includes walkthroughs, examples, `LAB/W11_Lab.ipynb`, lab answers and a demo project. | Built the Streamlit interface (`main.py` and `pages/`): login/register, Data, Dashboard and Manage. |
| Week 12 | `Week 12 - Intelligence and Deployment` | API key safety, calling the ChatGPT API, testing without the network, deploying, and finishing the project. Includes walkthroughs, examples, `LAB/W12_Lab.ipynb` and a finished demo project. | Added the Ask AI page (`pages/4_Ask_AI.py`), the AI helper (`app_model/ai.py`), automatic tests (`tests/test_project.py`) and this README. |

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API (Week 8)
python load_data.py         # put it in the database (Week 10)
streamlit run main.py       # start the app
```

To use the **Ask AI** page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put
your Groq or OpenAI key in it (never upload that file). Run the tests with `python -m pytest`.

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
| `tests/` | automatic checks that need no internet |
