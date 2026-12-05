# Expense Sharing Application

A web app for groups to record shared expenses, see who owes whom, and record settlements.

> **Status:** starter scaffold. The backend and frontend contain minimal starter code; most module files are empty placeholders. The features and APIs below are planned, not yet implemented.

## Features

- Registration and login
- Group and member management
- Expenses split equally, by exact amounts, or by percentages
- Individual balances and suggested payments
- Settlement recording
- Expense and payment history
- Notifications for new expenses

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL, SQLAlchemy, Alembic |
| Authentication | JWT, Argon2 |

## Architecture

1. **Presentation:** React pages and components
2. **Business logic:** FastAPI routes and services, with the Strategy pattern for splits
3. **Data:** repositories, SQLAlchemy models and PostgreSQL

## Project Structure

```text
expense-sharing-app/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── context/
│   │   ├── hooks/
│   │   ├── routes/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── strategies/
│   │   ├── repositories/
│   │   ├── core/
│   │   ├── utils/
│   │   ├── database.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
├── docs/
├── .gitignore
└── README.md
```

`backend/alembic/` is created when you initialize migrations.

## Getting Started

You need Python, Node.js (with npm) and PostgreSQL. Run each block from the project root.

### 1. Database

```sql
CREATE DATABASE expense_sharing_db;
```

### 2. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
copy .env.example .env          # macOS / Linux: cp .env.example .env
uvicorn app.main:app --reload
```

Set your database password and secret key in `.env`. API docs: http://localhost:8000/docs

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

### 4. Migrations (after writing the models)

Run inside `backend/`:

```bash
alembic init alembic
# Set the database URL and model metadata in alembic/env.py
alembic revision --autogenerate -m "Initial database schema"
alembic upgrade head
```

## Data Models

| Model | Fields |
|---|---|
| User | id, name, email, password_hash, created_at |
| Group | id, name, created_by, created_at |
| GroupMember | id, group_id, user_id, role, joined_at |
| Expense | id, group_id, paid_by, description, total_amount_paise, split_type, created_at |
| Split | id, expense_id, user_id, amount_paise |
| Settlement | id, group_id, paid_by, received_by, amount_paise, created_at |
| Notification | id, user_id, group_id, message, is_read, created_at |

## Planned API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /auth/register | Register |
| POST | /auth/login | Log in |
| POST, GET | /groups | Create or list groups |
| POST | /groups/{group_id}/members | Add a member |
| DELETE | /groups/{group_id}/members/{user_id} | Remove a member |
| POST, GET | /groups/{group_id}/expenses | Add or list expenses |
| GET, PUT, DELETE | /expenses/{expense_id} | View, update or delete an expense |
| GET | /groups/{group_id}/balances | Net balances |
| GET | /groups/{group_id}/debts | Who owes whom |
| POST, GET | /groups/{group_id}/settlements | Record or list settlements |
| GET | /notifications | List notifications |
| PATCH | /notifications/{notification_id}/read | Mark as read |

Real-time notifications over WebSockets are planned after database-backed notifications.

## Split Methods

- **Equal:** leftover paise are distributed deterministically.
- **Exact:** shares must add up to the expense total.
- **Percentage:** every participant needs a non-negative percentage, totalling 100%.

`Net balance = total paid - total share`, adjusted for settlements. A positive balance means the member is owed money.

## Business Rules

- Protected APIs require authentication; group data is visible only to members.
- Only authorized members can manage membership.
- Payers and participants must belong to the group.
- Expense amounts and shares cannot be negative.
- Settlements must be positive, between two different members, and no more than the outstanding debt.
- Money is stored as integer paise; floating-point arithmetic is not used.
- Expenses and their splits are saved in one transaction.
- Concurrent operations must not leave balances inconsistent.
- Historical records are preserved.