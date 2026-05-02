# Study Tracker - Complete Setup & Documentation

## Project Overview

Study Tracker is a comprehensive web application for managing daily study goals across multiple subjects. It features:

- **Real-time Progress Tracking** for 5 subjects (Maths, English, Reasoning, Polity, Geography)
- **Interactive Dashboard** with visual progress indicators
- **Detailed Analytics** with trend charts and insights
- **Customizable Daily Goals** for each subject
- **Progress History** tracking and visualization
- **Dark/Light Theme** support
- **Responsive Design** for mobile and desktop

---

## Technology Stack

### Frontend

- **React 18.x** - UI framework
- **React Router v6** - Navigation
- **Axios** - HTTP client
- **Recharts** - Data visualization
- **CSS3** - Modern styling with CSS variables

### Backend

- **Python 3.8+** - Programming language
- **Flask 3.0** - Web framework
- **SQLAlchemy 2.0** - ORM
- **PostgreSQL/SQLite** - Database
- **Flask-JWT-Extended** - Authentication
- **Marshmallow** - Data validation

---

## Project Structure

```
tracker/
├── frontend/                    # React application
│   ├── public/
│   ├── src/
│   │   ├── components/         # Reusable React components
│   │   ├── pages/              # Page components
│   │   ├── services/           # API services
│   │   ├── hooks/              # Custom React hooks
│   │   ├── context/            # React context providers
│   │   ├── utils/              # Utility functions
│   │   ├── assets/             # Images, fonts
│   │   ├── App.jsx
│   │   └── index.js
│   ├── package.json
│   └── README.md
│
├── backend/                     # Python Flask application
│   ├── app/
│   │   ├── models/             # Database models
│   │   ├── schemas/            # Marshmallow schemas
│   │   ├── services/           # Business logic
│   │   ├── routes/             # API endpoints
│   │   ├── middleware/         # Custom middleware
│   │   ├── utils/              # Utility functions
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── main.py
│   ├── tests/                  # Unit and integration tests
│   ├── requirements.txt
│   ├── .env.example
│   ├── run.py
│   └── README.md
│
├── ARCHITECTURE.md             # Detailed architecture plan
└── README.md                   # This file
```

---

## Setup Instructions

### Prerequisites

- Node.js 16+ and npm/yarn
- Python 3.8+
- PostgreSQL or SQLite

### Frontend Setup

1. **Navigate to frontend directory**

   ```bash
   cd tracker
   ```

2. **Install dependencies**

   ```bash
   npm install
   ```

3. **Create .env file**

   ```bash
   REACT_APP_API_URL=http://localhost:5000/api
   ```

4. **Start development server**

   ```bash
   npm start
   ```

   App will be available at `http://localhost:3000`

5. **Build for production**
   ```bash
   npm run build
   ```

### Backend Setup

1. **Navigate to backend directory**

   ```bash
   cd backend
   ```

2. **Create virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file**

   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**

   ```bash
   flask shell
   >>> from app import db, create_app
   >>> app = create_app()
   >>> with app.app_context():
   ...     db.create_all()
   >>> exit()
   ```

6. **Run development server**
   ```bash
   python run.py
   ```
   API will be available at `http://localhost:5000/api`

---

## API Documentation

### Authentication Endpoints

#### Register User

```
POST /api/auth/register
Content-Type: application/json

{
  "username": "student123",
  "email": "student@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123"
}
```

#### Login

```
POST /api/auth/login
Content-Type: application/json

{
  "username": "student123",
  "password": "securepass123"
}

Response:
{
  "message": "Login successful",
  "access_token": "eyJ0eXAi...",
  "user": { ... }
}
```

#### Get Profile

```
GET /api/auth/profile
Authorization: Bearer {access_token}
```

### Subject Endpoints

#### Get All Subjects

```
GET /api/subjects
Authorization: Bearer {access_token}

Response:
[
  {
    "id": 1,
    "name": "Maths",
    "emoji": "📐",
    "color": "#6366f1",
    "goals": [...]
  },
  ...
]
```

#### Get Subject Details

```
GET /api/subjects/{subject_id}
Authorization: Bearer {access_token}
```

#### Create Subject

```
POST /api/subjects
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name": "New Subject",
  "emoji": "📚",
  "color": "#6366f1",
  "description": "Subject description"
}
```

### Progress Endpoints

#### Get Today's Progress

```
GET /api/progress/today
Authorization: Bearer {access_token}
```

#### Get Subject Progress

```
GET /api/progress/{subject_id}?date=2024-01-15
Authorization: Bearer {access_token}
```

#### Update Progress

```
POST /api/progress/update
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "subject_id": 1,
  "goal_id": 1,
  "completed_count": 20,
  "notes": "Completed first 20 questions"
}
```

#### Get Progress History

```
GET /api/progress/history?subject_id=1&days=7
Authorization: Bearer {access_token}
```

### Statistics Endpoints

#### Daily Stats

```
GET /api/stats/daily
Authorization: Bearer {access_token}
```

#### Weekly Stats

```
GET /api/stats/weekly
Authorization: Bearer {access_token}
```

#### Current Streak

```
GET /api/stats/streak
Authorization: Bearer {access_token}
```

#### Subject Performance

```
GET /api/stats/subject-performance?days=7
Authorization: Bearer {access_token}
```

---

## Features Explained

### 1. Dashboard

- **Daily Overview**: Visual circular progress ring showing overall completion
- **Subject Cards**: Individual cards for each subject with progress bars
- **Quick Stats**: Summary of key metrics
- **Quick Actions**: Fast access to common tasks

### 2. Subject Detail Page

- **Goal Breakdown**: Visual display of all sub-goals
- **Progress Bars**: Real-time progress for each goal
- **Update Form**: Input form to log accomplishments
- **History Timeline**: Recent updates and timestamps

### 3. Analytics

- **7-Day Trend Chart**: Line graph showing daily progress
- **Subject Performance**: Bar chart comparing subjects
- **Distribution Chart**: Pie chart showing task breakdown
- **Key Insights**: AI-generated recommendations

### 4. Settings

- **Goal Customization**: Adjust daily targets per subject
- **Theme Selection**: Light/Dark mode toggle
- **Data Management**: Export/import functionality
- **Profile Settings**: User preferences

---

## Daily Goals Configuration

### Default Daily Goals

| Subject       | Goals                                            |
| ------------- | ------------------------------------------------ |
| **Maths**     | 40 questions                                     |
| **English**   | 3 new words, 1 new concept, 10 related questions |
| **Reasoning** | 40 questions                                     |
| **Polity**    | 1 new topic, 10 related questions                |
| **Geography** | 1 new topic, 10 related questions                |

These can be customized in the Settings page.

---

## User Interaction Flow

### Daily Workflow

1. **Morning**
   - Open app → See Dashboard
   - Check overall daily progress (starts at 0%)
   - Review today's goals for each subject

2. **Throughout Day**
   - Click on a subject card
   - Navigate to SubjectDetail page
   - Update progress for each goal
   - Submit and see real-time update

3. **Evening**
   - Visit Analytics page
   - Review daily performance
   - Check weekly trends
   - Plan for next day

4. **Customization (Anytime)**
   - Go to Settings
   - Adjust daily goals
   - Change theme
   - Export data

---

## Database Schema

### Users Table

```sql
id (PK)
username (UNIQUE)
email (UNIQUE)
password_hash
theme_preference
created_at
updated_at
```

### Subjects Table

```sql
id (PK)
user_id (FK)
name
emoji
description
color
created_at
updated_at
```

### Goals Table

```sql
id (PK)
subject_id (FK)
goal_name
daily_target
target_type
order
created_at
updated_at
```

### Progress Table

```sql
id (PK)
user_id (FK)
subject_id (FK)
date
goal_id (FK)
completed_count
notes
created_at
updated_at
UNIQUE(user_id, subject_id, goal_id, date)
```

---

## Security Considerations

- **Password Hashing**: bcrypt for secure password storage
- **JWT Authentication**: Bearer token-based API authentication
- **CORS Protection**: Configured origins for cross-origin requests
- **Input Validation**: Marshmallow schemas validate all inputs
- **SQL Injection Prevention**: SQLAlchemy parameterized queries
- **HTTPS**: Enable in production

---

## Performance Optimization

- **Lazy Loading**: Components load on demand
- **Database Indexing**: Indexes on frequently queried fields
- **Caching**: Client-side and server-side caching strategies
- **Pagination**: Large datasets are paginated
- **Compression**: GZIP compression for responses

---

## Testing

### Backend Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# With coverage
pytest --cov=app
```

### Frontend Tests

```bash
# Run tests
npm test

# Run with coverage
npm test -- --coverage
```

---

## Deployment

### Frontend Deployment (Vercel/Netlify)

```bash
npm run build
# Upload build/ folder to hosting
```

### Backend Deployment (Heroku/Railway)

```bash
# Create .env with production values
git push heroku main
```

---

## Troubleshooting

### Common Issues

1. **CORS Error**
   - Check `CORS_ORIGINS` in backend `.env`
   - Ensure frontend URL is whitelisted

2. **Database Connection Error**
   - Verify `DATABASE_URL` in `.env`
   - Check database server is running

3. **Authentication Failed**
   - Verify JWT tokens are being sent in Authorization header
   - Check token expiration time

4. **API Not Responding**
   - Ensure backend server is running on port 5000
   - Check firewall settings

---

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## License

This project is licensed under the MIT License.

---

## Support

For issues, questions, or suggestions:

- Open an issue on GitHub
- Contact: support@studytracker.app

---

**Happy Learning! 🚀📚**
