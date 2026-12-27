# 📚 CST1510 — Coursework 2: Quake Watch

> A first-year Python programming module: **Week 8 (APIs)** → **Week 12 (AI & deployment)**
>
> 📍 *Course code:* CST1510 · 🌿 Branch: `main` · 📨 Remote: `github.com/MtawqeeriQ/CST1510-CW2.git`

---

## 🗂️ Repository Structure

```text
📦 CST1510-CW2
├── 📖 README.md                           ← this file
├── 📄 .gitignore                          (keeps secrets and local files out of Git)
├── 📄 requirements.txt                    (Python packages needed by the app)
├── 📄 main.py                             (Week 11: home page — register and log in)
├── 📂 pages/
│   ├── 📄 1_Data.py                       (look at, search, filter and sort the data)
│   ├── 📄 2_Dashboard.py                  (headline numbers and charts)
│   ├── 📄 3_Manage.py                     (add, edit and delete rows)
│   └── 📄 4_Ask_AI.py                     (Week 12: chat with an AI about the data)
├── 📂 app_model/
│   ├── 📄 db.py, schema.py                (database connection and tables)
│   ├── 📄 users.py, session.py            (bcrypt login and session state)
│   ├── 📄 records.py                      (safe database queries)
│   └── 📄 ai.py                           (Week 12: data summary and AI call)
├── 📄 fetch_data.py                       (Week 8: USGS earthquake API → DATA/raw.csv)
├── 📄 load_data.py                        (Week 10: CSV and users → DATA/app.db)
├── 📄 auth.py                             (Week 9: terminal register/login example)
├── 📂 DATA/
│   ├── 📄 raw.csv                         (downloaded earthquake data)
│   └── ... app.db and users.txt stay local and are ignored by Git
├── 📂 tests/test_project.py               (Week 12: automatic checks, no internet needed)
├── 📂 .streamlit/secrets.toml.example     (safe template for the AI key)
├── 📄 Technical report Muhammad Tawqeer, M01099924.docx
│
├── 📂 Week 08 - Pulling Real Data
│   ├── 📂 01 - Calling a Web API/ ... 04 - From Functions to a Class/
│   ├── 📂 LAB/W08_Lab.ipynb
│   └── 📂 DEMO/project/                    (finished Week 8 example)
├── 📂 Week 09 - Hashing and Auth
│   ├── 📂 01 - Why Hash, Not Encrypt/ ... 04 - Keeping Secrets Out of Code/
│   ├── 📂 LAB/W09_Lab.ipynb
│   └── 📂 DEMO/project/                    (finished Week 9 example)
├── 📂 Week 10 - SQL, Properly
│   ├── 📂 01 - Connecting and Creating Tables/ ... 05 - Splitting Code into a Package/
│   ├── 📂 LAB/W10_SQL_Basics.ipynb, W10_Lab.ipynb
│   └── 📂 DEMO/project/                    (finished Week 10 example)
├── 📂 Week 11 - Streamlit Dashboard
│   ├── 📂 01 - Your First App/ ... 04 - Layout, Caching and Deployment/
│   ├── 📂 LAB/W11_Lab.ipynb, W11_lab_answers.py
│   └── 📂 DEMO/project/                    (finished Week 11 example)
└── 📂 Week 12 - Intelligence and Deployment
    ├── 📂 01 - API Keys, Reviewed/ ... 04 - Deploying/
    ├── 📂 LAB/W12_Lab.ipynb
    └── 📂 DEMO/project/                    (finished project example)
```

---

## 🗺️ Weeks at a Glance

| Week | Folder | Main idea | What I added to Quake Watch |
|---|---|---|---|
| **Week 8** | `Week 08 - Pulling Real Data` | Get real data from a web API | `fetch_data.py` gets earthquakes from the USGS API and saves `DATA/raw.csv` |
| **Week 9** | `Week 09 - Hashing and Auth` | Hash passwords and keep secrets safe | `auth.py` registers and logs in users with bcrypt |
| **Week 10** | `Week 10 - SQL, Properly` | Store data safely in SQLite | `load_data.py`, `DATA/app.db`, and the `app_model/` package |
| **Week 11** | `Week 11 - Streamlit Dashboard` | Build an interactive web app | `main.py` and the Data, Dashboard and Manage pages |
| **Week 12** | `Week 12 - Intelligence and Deployment` | Add AI, tests and finish the project | Ask AI page, AI helper, tests, README and project setup |

---

## 📚 Learning Materials by Week

### 📁 Week 8 — Pulling Real Data

**Goal:** call a web API, read the reply, clean it with pandas and save a CSV file.

| Folder / File | What it teaches |
|---|---|
| `01 - Calling a Web API/` | GET requests, status codes, `.json()`, handling errors and response headers |
| `02 - Reading Files from the Web/` | Downloading a CSV, nested JSON and tidying a table with pandas |
| `03 - Light Regex/` | Finding and cleaning messy text with patterns |
| `04 - From Functions to a Class/` | The same code written with functions and then as a class |
| `LAB/W08_Lab.ipynb` | Step-by-step lab notebook |
| `DEMO/project/` | Finished example that turns live earthquake data into `raw.csv` |

**In Quake Watch:** `fetch_data.py` asks the USGS earthquake API for recent earthquakes, tidies the nested JSON with pandas and saves the result to `DATA/raw.csv`.

---

### 📁 Week 9 — Hashing and Auth

**Goal:** store passwords as hashes, check passwords safely and keep secrets out of code.

| Folder / File | What it teaches |
|---|---|
| `01 - Why Hash, Not Encrypt/` | The difference between hashing and encryption, and why plain hashing is not enough |
| `02 - bcrypt in Python/` | `bcrypt.hashpw`, `bcrypt.checkpw`, salts and the cost factor |
| `03 - Register and Login/` | Registering and logging in users with a text file |
| `04 - Keeping Secrets Out of Code/` | Environment variables and `.gitignore` for secret files |
| `LAB/W09_Lab.ipynb` | Step-by-step lab notebook |
| `DEMO/project/` | Finished Week 9 example with `auth.py` |

**In Quake Watch:** `auth.py` has the terminal register/login functions. Users are stored with bcrypt hashes, never plain-text passwords. The same hashing logic is later used by `app_model/users.py`.

---

### 📁 Week 10 — SQL, Properly

**Goal:** move from text files to a SQLite database and organise the code into a package.

| Folder / File | What it teaches |
|---|---|
| `01 - Connecting and Creating Tables/` | Connecting to SQLite, creating tables, data types and schemas |
| `02 - Inserting and Querying/` | `INSERT`, `SELECT`, `WHERE`, injection safety, `COUNT` and `GROUP BY` |
| `03 - Updating, Deleting and the Safe Pattern/` | `UPDATE`, `DELETE` and the safe `with` connection pattern |
| `04 - Migrating Real Data In/` | Moving CSV data and users into database tables with pandas |
| `05 - Splitting Code into a Package/` | Modules, `__init__.py`, imports and package structure |
| `LAB/W10_SQL_Basics.ipynb` | Extra SQL practice notebook |
| `LAB/W10_Lab.ipynb` | Step-by-step lab notebook |
| `DEMO/project/` | Finished example with the `app_model` package |

**In Quake Watch:** `load_data.py` copies `DATA/raw.csv` and users into `DATA/app.db`. The `app_model/` package holds `db.py`, `schema.py`, `users.py`, `records.py`, `session.py` and `ai.py`. Queries use `?` placeholders, and functions that change data use `with conn:`.

---

### 📁 Week 11 — Streamlit Dashboard

**Goal:** build a multi-page Streamlit app with login, data tools and charts.

| Folder / File | What it teaches |
|---|---|
| `01 - Your First App/` | Streamlit scripts, pages and reruns |
| `02 - Displaying Data and Widgets/` | Tables, widgets, filters and charts |
| `03 - Wiring In Your Login/` | Forms, `session_state`, protected pages and the login guard |
| `04 - Layout, Caching and Deployment/` | Columns, tabs, `pages/` folder, caching and deployment basics |
| `LAB/W11_Lab.ipynb` | Step-by-step lab notebook |
| `LAB/W11_lab_answers.py` | Reference answers for the lab |
| `DEMO/project/` | Finished multi-page Streamlit example |

**In Quake Watch:**

| Page | What it does |
|---|---|
| `main.py` | Home page: register, log in and log out |
| `pages/1_Data.py` | Show the data, search it, filter numbers and sort rows |
| `pages/2_Dashboard.py` | Headline numbers, bar charts and a line chart |
| `pages/3_Manage.py` | Add a row, edit one value or delete a row |
| `app_model/session.py` | Remembers the logged-in user and protects the other pages |

---

### 📁 Week 12 — Intelligence and Deployment

**Goal:** add an AI assistant, test the app without the network and finish the project.

| Folder / File | What it teaches |
|---|---|
| `01 - API Keys, Reviewed/` | Loading a key safely and making an AI feature optional |
| `02 - Calling the ChatGPT API/` | Chat messages, roles, conversation history and using Groq |
| `03 - Testing Your App/` | pytest, temporary test files and fakes instead of real network calls |
| `04 - Deploying/` | The deployment checklist and a preflight check script |
| `LAB/W12_Lab.ipynb` | Step-by-step final lab notebook |
| `DEMO/project/` | The instructor's finished Quake Watch project |

**In Quake Watch:**

- `app_model/ai.py` builds a short summary of the data and asks an AI model about it. It supports Groq (free tier) or OpenAI through the same `openai` package.
- `pages/4_Ask_AI.py` is the chat page. It reads the key from `AI_API_KEY` or `.streamlit/secrets.toml`, and shows simple setup steps if no key is found.
- `tests/test_project.py` checks users, records and the AI helper without needing the internet or a real API key.
- `requirements.txt` lists the packages needed to run the app.
- `.streamlit/secrets.toml.example` is a safe template for the real secrets file.
- Deployment is optional for this project: **Not deployed yet.**

---

## 🚀 Run Quake Watch

From the project folder:

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # Week 8: get the earthquake data into DATA/raw.csv
python load_data.py         # Week 10: put the data into DATA/app.db
streamlit run main.py       # Week 11–12: start the web app
```

Then open the local address Streamlit prints (usually `http://localhost:8501`), register an account and log in.

**To use the Ask AI page:**

1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Put your Groq or OpenAI key in place of `paste-your-key-here`.
3. Restart the app.

You can also set an environment variable called `AI_API_KEY` instead of creating the secrets file.

---

## 🧪 Tests

```bash
python -m pytest tests
```

The tests use temporary databases and a fake AI client. They do not need the internet or a real API key.

---

## 🔐 Secrets & Private Files

`.gitignore` is kept in the project on purpose. It prevents private or local files from being uploaded to GitHub:

- `.streamlit/secrets.toml` — the real API key
- `.env` and other `*.env` files — more secret settings
- `*.db` — the local database (`DATA/app.db`)
- `DATA/users.txt` — real user data
- `.venv/`, `__pycache__/`, `.pytest_cache/` and `practice/` — local tools and caches

Only `.streamlit/secrets.toml.example` is safe to commit. It contains a placeholder, not a real key.

---

## ✅ Assessment Checklist

| Item | Where |
|---|---|
| Working Streamlit app | `main.py`, `pages/`, `app_model/` |
| Week 8–12 learning materials | `Week 08` to `Week 12` folders (walkthroughs, examples, labs and demos) |
| Root README with all weeks and run steps | `README.md` |
| Technical report | `Technical report Muhammad Tawqeer, M01099924.docx` |
| Automatic tests | `tests/test_project.py` |
| Safe secrets template | `.streamlit/secrets.toml.example` |
| Deployment status | **Not deployed yet** |
