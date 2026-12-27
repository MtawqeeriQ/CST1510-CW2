# 📚 CST1510 — Coursework 2: Quake Watch

> A first-year Python programming module: **Week 8 (APIs)** → **Week 12 (AI & deployment)**
>
> 📍 *Course code:* CST1510 · 🌿 Branch: `main` · 📨 Remote: `github.com/MtawqeeriQ/CST1510-CW2.git`

---

## 🗂️ Repository Structure

```text
📦 CST1510-CW2
├── 📖 README.md                              ← this file
├── 📂 Week 08 - Pulling Real Data
│   ├── 📄 README.md                          (this week's layout)
│   ├── 📂 01 - Calling a Web API/ ... 04 - From Functions to a Class/
│   ├── 📂 LAB/W08_Lab.ipynb                  (step-by-step lab)
│   └── 📂 DEMO/project/                      (finished Week 8 example)
├── 📂 Week 09 - Hashing and Auth
│   ├── 📄 README.md                          (this week's layout)
│   ├── 📂 01 - Why Hash, Not Encrypt/ ... 04 - Keeping Secrets Out of Code/
│   ├── 📂 LAB/W09_Lab.ipynb                  (step-by-step lab)
│   └── 📂 DEMO/project/                      (finished Week 9 example)
├── 📂 Week 10 - SQL, Properly
│   ├── 📄 README.md                          (this week's layout)
│   ├── 📂 01 - Connecting and Creating Tables/ ... 05 - Splitting Code into a Package/
│   ├── 📂 LAB/W10_Lab.ipynb · W10_SQL_Basics.ipynb   (step-by-step lab + SQL practice)
│   └── 📂 DEMO/project/                      (finished Week 10 example)
├── 📂 Week 11 - Streamlit Dashboard
│   ├── 📄 README.md                          (this week's layout)
│   ├── 📂 01 - Your First App/ ... 04 - Layout, Caching and Deployment/
│   ├── 📂 LAB/W11_Lab.ipynb · W11_lab_answers.py     (lab + reference answers)
│   └── 📂 DEMO/project/                      (finished Week 11 example)
└── 📂 Week 12 - Intelligence and Deployment
    ├── 📄 README.md                          (this week's layout)
    ├── 📂 01 - API Keys, Reviewed/ ... 04 - Deploying/
    ├── 📂 LAB/W12_Lab.ipynb                  (step-by-step final lab)
    └── 📂 DEMO/project/                      (finished project example)
```

---

## 🗺️ Weeks at a Glance

| Week | Folder | Main idea | What I built for Quake Watch |
|---|---|---|---|
| **Week 8** | `Week 08 - Pulling Real Data` | Get real data from a web API | Downloaded recent earthquake data from the USGS API and saved it as a table |
| **Week 9** | `Week 09 - Hashing and Auth` | Hash passwords and keep secrets safe | Added secure password hashing and a simple login example |
| **Week 10** | `Week 10 - SQL, Properly` | Store data safely in SQLite | Stored earthquake rows and users in a local SQLite database |
| **Week 11** | `Week 11 - Streamlit Dashboard` | Build an interactive web app | Built the Streamlit app with login, data viewing, a dashboard and data management |
| **Week 12** | `Week 12 - Intelligence and Deployment` | Add AI, tests and finish the project | Added the Ask AI chat page, automatic tests, README and technical report |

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
| `DEMO/project/` | Finished example that turns live earthquake data into a CSV table |

**In Quake Watch:** Quake Watch asks the USGS earthquake API for recent earthquakes, tidies the nested JSON with pandas and saves the result as a clean table.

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
| `DEMO/project/` | Finished Week 9 example with a terminal login |

**In Quake Watch:** Users are stored with bcrypt hashes, never plain-text passwords. The same hashing logic is later used by the web app login.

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
| `DEMO/project/` | Finished example split into a small Python package |

**In Quake Watch:** The CSV data and users are copied into a local SQLite database. The app's code is split into a small package. Queries use `?` placeholders, and functions that change data use `with conn:`.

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

| Part | What it does |
|---|---|
| Home page | Register, log in and log out |
| Data page | Show the data, search it, filter numbers and sort rows |
| Dashboard | Headline numbers, bar charts and a line chart |
| Manage page | Add a row, edit one value or delete a row |
| Login guard | Remembers the logged-in user and protects the other pages |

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

- The AI helper builds a short summary of the data and asks an AI model about it. It supports Groq (free tier) or OpenAI.
- The Ask AI page is the chat page. It reads the key safely and shows simple setup steps if no key is found.
- The automatic tests check users, records and the AI helper without needing the internet or a real API key.
- Deployment is optional for this project: **Not deployed yet.**

---

## 🧭 Quake Watch Project

The Quake Watch Streamlit app, database scripts, tests and technical report are in the repository root as part of this coursework submission.

<details>
<summary>🛠️ Run and test Quake Watch (click to open)</summary>

### Run the app

From the project folder:

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # Week 8: get the earthquake data into DATA/raw.csv
python load_data.py         # Week 10: put the data into DATA/app.db
streamlit run main.py       # Week 11–12: start the web app
```

Then open the local address Streamlit prints (usually `http://localhost:8501`), register an account and log in.

### Use the Ask AI page

1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Put your Groq or OpenAI key in place of `paste-your-key-here`.
3. Restart the app.

You can also set an environment variable called `AI_API_KEY` instead of creating the secrets file.

### Run the tests

```bash
python -m pytest tests
```

The tests use temporary databases and a fake AI client. They do not need the internet or a real API key.

### Secrets and private files

`.gitignore` keeps private or local files out of GitHub:

- `.streamlit/secrets.toml` — the real API key
- `.env` and other `*.env` files — more secret settings
- `*.db` — the local database
- `DATA/users.txt` — real user data
- `.venv/`, `__pycache__/`, `.pytest_cache/` and `practice/` — local tools and caches

Only `.streamlit/secrets.toml.example` is committed. It contains a placeholder, not a real key.

### Assessment checklist

| Item | Where |
|---|---|
| Working Streamlit app | `main.py`, `pages/`, `app_model/` |
| Week 8–12 learning materials | `Week 08` to `Week 12` folders |
| Root README with all weeks and run steps | `README.md` |
| Technical report | `Technical report Muhammad Tawqeer, M01099924.docx` |
| Automatic tests | `tests/test_project.py` |
| Safe secrets template | `.streamlit/secrets.toml.example` |
| Deployment status | **Not deployed yet** |

</details>
