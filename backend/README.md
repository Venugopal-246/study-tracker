# Study Tracker Backend - Setup & API Documentation

## Overview

Python Flask-based REST API for the Study Tracker application. Handles user authentication, subject management, progress tracking, and analytics.

## Tech Stack

- **Framework**: Flask 3.0
- **Database**: SQLAlchemy ORM with PostgreSQL/SQLite
- **Authentication**: Flask-JWT-Extended
- **Validation**: Marshmallow
- **CORS**: Flask-CORS

## Quick Start

### 1. Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Initialize Database

```bash
flask shell
>>> from app import db, create_app
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 5. Run Server

```bash
python run.py
```

Server runs at: **http://localhost:5000**

## Project Structure

```
backend/
├── app/
│   ├── models/
│   │   ├── user.py
│   │   ├── subject.py
│   │   ├── goal.py
│   │   ├── progress.py
│   │   └── progress_history.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── subjects.py
│   │   ├── goals.py
│   │   ├── progress.py
│   │   └── stats.py
│   ├── services/
│   │   ├── user_service.py
│   │   ├── subject_service.py
│   │   ├── progress_service.py
│   │   └── stats_service.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── subject.py
│   │   ├── goal.py
│   │   └── progress.py
│   ├── config.py
│   └── main.py
├── tests/
├── requirements.txt
├── .env.example
└── run.py
```

## API Endpoints

### Authentication

#### POST /api/auth/register

Register new user

```json
{
  "username": "student123",
  "email": "student@example.com",
  "password": "pass123",
  "password_confirm": "pass123"
}
```

#### POST /api/auth/login

Login user

```json
{
  "username": "student123",
  "password": "pass123"
}
```

Response: `{ "access_token": "...", "user": {...} }`

#### GET /api/auth/profile

Get current user profile (requires JWT)

#### PUT /api/auth/profile

Update user profile (requires JWT)

#### POST /api/auth/logout

Logout user (requires JWT)

### Subjects

#### GET /api/subjects

Get all subjects for user

#### GET /api/subjects/{id}

Get subject details

#### POST /api/subjects

Create new subject

```json
{
  "name": "Subject Name",
  "emoji": "📚",
  "color": "#6366f1",
  "description": "Description"
}
```

#### PUT /api/subjects/{id}

Update subject

#### DELETE /api/subjects/{id}

Delete subject

#### GET /api/subjects/{id}/goals

Get goals for subject

### Progress

#### GET /api/progress/today

Get today's progress for all subjects

#### GET /api/progress/{subject_id}

Get subject progress

- Query params: `?date=YYYY-MM-DD`

#### POST /api/progress/update

Update progress

```json
{
  "subject_id": 1,
  "goal_id": 1,
  "completed_count": 20,
  "notes": "Optional notes"
}
```

#### GET /api/progress/history

Get progress history

- Query params: `?subject_id=1&days=7`

### Statistics

#### GET /api/stats/daily

Get daily statistics

#### GET /api/stats/weekly

Get weekly statistics

#### GET /api/stats/streak

Get current streak

#### GET /api/stats/subject-performance

Get best performing subject

- Query params: `?days=7`

#### GET /api/stats/trends

Get trend data for charts

- Query params: `?days=7`

## Database Models

### User

- id (PK)
- username (UNIQUE)
- email (UNIQUE)
- password_hash
- theme_preference
- created_at
- updated_at

### Subject

- id (PK)
- user_id (FK)
- name
- emoji
- color
- description
- created_at
- updated_at

### Goal

- id (PK)
- subject_id (FK)
- goal_name
- daily_target
- target_type (questions/words/concepts/topics)
- order
- created_at

### Progress

- id (PK)
- user_id (FK)
- subject_id (FK)
- date
- goal_id (FK)
- completed_count
- notes
- created_at
- updated_at

## Configuration

### .env Variables

```
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///study_tracker.db
JWT_SECRET_KEY=your-jwt-secret
CORS_ORIGINS=http://localhost:3000
DEBUG=True
```

## Services

### UserService

- register_user()
- get_user_by_username()
- get_user_by_id()
- update_user()

### SubjectService

- get_user_subjects()
- get_subject_by_id()
- create_subject()
- update_subject()
- delete_subject()
- create_default_subjects()

### ProgressService

- get_user_progress_for_date()
- get_subject_progress_for_date()
- update_or_create_progress()
- get_progress_history()
- record_daily_snapshot()

### StatsService

- calculate_daily_stats()
- calculate_weekly_stats()
- calculate_streak()
- get_best_subject()

## Testing

```bash
# Run all tests
pytest

# Run specific test
pytest tests/test_auth.py

# With coverage
pytest --cov=app
```

## Error Handling

All endpoints return JSON with appropriate HTTP status codes:

- `200`: Success
- `201`: Created
- `400`: Bad request (validation error)
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not found
- `500`: Server error

## Security

- Passwords hashed with bcrypt
- JWT tokens for API authentication
- CORS protection
- Input validation with Marshmallow
- SQL injection prevention via SQLAlchemy

## Deployment

### Heroku

```bash
heroku create your-app-name
git push heroku main
heroku config:set FLASK_ENV=production
```

### Railway

```bash
railway link
railway up
```

## Notes

- Default subjects created automatically on first login
- JWT tokens expire after 24 hours
- SQLite used in development, PostgreSQL recommended for production
- All dates stored in ISO format (YYYY-MM-DD)

---

**API Documentation** - Version 1.0.0
