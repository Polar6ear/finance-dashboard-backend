# ⚡ Finance Dashboard API — _“Control the Flow of Money”_

> _“In a world where every rupee leaves a trace… only some have the power to see it all.”_

A backend system for managing financial records with **strict role-based access control**, built using FastAPI.

Not just CRUD.
This is a **permission-driven system** where every endpoint respects hierarchy.

---

## 🧠 The Concept

Three roles. Three levels of power:

- 👁️ **Viewer** — can only observe (limited access)
- 📊 **Analyst** — can analyze data, trends, insights
- 👑 **Admin** — full control over the system

> Not everyone sees everything. And that's intentional.

---

## ⚙️ Tech Stack

- **FastAPI** → blazing fast APIs with auto docs
- **SQLAlchemy** → clean ORM layer
- **SQLite** → lightweight & zero setup
- **JWT Auth** → secure token-based login
- **Pydantic** → strict input validation
- **bcrypt** → passwords are always hashed

---

## 🏗️ Project Structure

```
app/
├── main.py            → entry point
├── database.py        → DB config
├── auth.py            → JWT + hashing
├── dependencies.py    → role-based guards
├── models/            → DB tables
├── schemas/           → request/response validation
└── routers/           → API routes
```

---

## 🔐 Authentication Flow

### 1. Register

```
POST /auth/register
```

### 2. Login

```
POST /auth/login
```

Returns:

```
{
  "access_token": "...",
  "token_type": "bearer"
}
```

### 3. Use Token

```
Authorization: Bearer <token>
```

---

## 🧩 Role Permissions

| Action                  | Viewer | Analyst | Admin |
| ----------------------- | ------ | ------- | ----- |
| View recent activity    | ✅     | ✅      | ✅    |
| View records            | ❌     | ✅      | ✅    |
| Dashboard analytics     | ❌     | ✅      | ✅    |
| Create / update records | ❌     | ❌      | ✅    |
| Delete records          | ❌     | ❌      | ✅    |
| Manage users            | ❌     | ❌      | ✅    |

---

## 💰 Financial Records

Each record contains:

- amount
- type → income / expense
- category → salary / food / rent / travel
- date
- notes

✔ Supports:

- filtering
- search
- pagination
- soft delete

---

## 📊 Dashboard APIs

| Endpoint                | Description                    |
| ----------------------- | ------------------------------ |
| `/dashboard/summary`    | total income, expense, balance |
| `/dashboard/categories` | category-wise totals           |
| `/dashboard/recent`     | latest transactions            |
| `/dashboard/trends`     | monthly insights               |

---

## 🧠 Design Decisions

- **Soft delete (records)** → keeps history intact
- **Hard delete (users)** → simplifies user management
- **Centralized auth (dependencies.py)** → clean & scalable
- **Fixed categories** → consistent analytics

---

## 🚀 Run Locally

```
git clone <repo>
cd finance-backend

python -m venv env
source env/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

Run tests:

```
pytest -v
```

Includes:

- auth tests
- role access tests
- record CRUD tests

---

## 🔮 Future Upgrades

- env-based SECRET_KEY
- PostgreSQL support
- refresh tokens
- Docker setup
- rate limiting
- full test coverage

---

## 🏁 Final Note

> This isn't just an API.
> It's a system where **data visibility = power**.

And only admins hold absolute control ⚡
