# Smart Expense Tracker - Backend

A RESTful backend API for managing users, categories, expenses, and monthly reports.  
Built using **FastAPI**, **PostgreSQL**, and **SQLAlchemy** with asynchronous support.

---

## Features

- **User Management**
  - Create and list users
- **Category Management**
  - Create and list categories
- **Expense Management**
  - Add expenses for users
  - Fetch expenses per user
- **Monthly Reports**
  - Generate monthly expense summaries per user
  - Group expenses by category
- **Validation & Error Handling**
  - Input validation using Pydantic models
  - Returns structured error messages

---

## Technologies Used

- **Backend Framework:** FastAPI  
- **Database:** PostgreSQL  
- **ORM:** SQLAlchemy (Async)  
- **API Docs:** Swagger UI (`/docs`) and Redoc (`/redoc`)  
- **HTTP Server:** Uvicorn  

---

## Installation

1. Clone the repository:

```bash
git clone : https://github.com/Chinthurajendran/Smart-Expense-Tracker-backend
cd backend
