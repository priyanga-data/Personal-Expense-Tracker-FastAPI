# Personal Expense Tracker with FastAPI

A Python-based Personal Expense Tracker that helps users record, manage, and analyze their daily expenses. This project integrates a Streamlit frontend with a FastAPI backend and SQLite database.

## Features

- Add new expenses with amount, category, and date.
- Retrieve all stored expenses through REST API endpoints.
- Update existing expense records.
- Delete expense records.
- Filter expenses by category.
- Calculate total expenses.
- Identify the highest expense.
- Store expense records in an SQLite database.

## Technologies Used

- Python
- Streamlit
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pandas
- REST API

## Project Structure

```text
Personal-Expense-Tracker-FastAPI/
│
├── api/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── expenses.db
│
├── Personal-Expense-Tracker/
│   ├── app.py
│   ├── expense_tracker.py
│   └── expenses.json
│
├── app.py
├── expense_tracker.py
├── expenses.json
├── requirements.txt
└── .gitignore
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/expenses` | Add an expense |
| GET | `/expenses` | Retrieve all expenses |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |
| GET | `/expenses/category/{category}` | Filter by category |
| GET | `/expenses/total` | Calculate total expenses |
| GET | `/expenses/highest` | Find highest expense |

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/priyanga-data/Personal-Expense-Tracker-FastAPI.git
cd Personal-Expense-Tracker-FastAPI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the FastAPI backend

```bash
cd api
pip install -r requirements.txt
uvicorn main:app --reload
```

### 4. Open API documentation

Visit:

http://127.0.0.1:8000/docs

### 5. Run the Streamlit application

Open another terminal from the project root:

```bash
streamlit run "Personal-Expense-Tracker/app.py"
```

### 6.📸 Application Screenshot

![Personal Expense Tracker Dashboard]
### 1. Dashboard
![Dashboard](Dashboard.png)

### 2. Expense Analysis
![Expense Analysis](expense_analysis.png)

### 3. Financial Analysis
![Financial Analysis](financial_analysis.png)

### 3. Budget Management
![Budget Management](budget_management.png)


## 🚀 Live Demo

Try the application here:

[**Personal Expense Tracker – Live Application**](https://personal-expense-tracker-fastapi-ktg35p6admvzurstrxoney.streamlit.app/)


## 🔌 FastAPI – Swagger UI

The backend API is built using FastAPI. Swagger UI allows users to explore and test the available API endpoints.

![FastAPI Swagger UI](screenshots/swagger-ui.png)

**API Documentation:** [Explore FastAPI Swagger UI](https://personal-expense-tracker-fastapi.onrender.com/docs)


## Learning Outcomes

- Understanding REST API development using FastAPI.
- Implementing CRUD operations.
- Connecting Python applications with SQLite.
- Working with SQLAlchemy ORM.
- Integrating a Streamlit frontend with a FastAPI backend.

## Author

**Priyanga S**

B.Tech – Information Technology
