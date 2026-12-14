
# OTT Content Aggregator API

A backend project that aggregates OTT content information across multiple streaming platforms.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Uvicorn

## Project Structure

```text
OTT Content Aggregator API/
│
├── app/
│   ├── database/
│   │   ├── base.py
│   │   └── connection.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── title.py
│   │   ├── genre.py
│   │   ├── platform.py
│   │   ├── associations.py
│   │   └── __init__.py
│   │
│   ├── main.py
│   └── __init__.py
│
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Iniyavarshne22/OTT-Content-Aggregator-API.git
cd OTT-Content-Aggregator-API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your local PostgreSQL database credentials.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, open:

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs

## Database Models

- User
- Title
- Genre
- Platform

## Database Relationships

- Titles and genres: Many-to-Many
- Titles and platforms: Many-to-Many

## Development Team

Seven-member development team.

## Project Status

Week 1: Initial project setup and database architecture.
