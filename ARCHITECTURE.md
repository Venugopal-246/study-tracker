# Study Tracker Application - Architecture Plan

## Overview

A personalized daily study tracker web application that helps users monitor progress across multiple subjects with customizable daily goals.

---

## 1. FRONTEND STRUCTURE (React)

### 1.1 Pages

- **Dashboard** (`src/pages/Dashboard.jsx`)
  - Overall daily progress overview
  - Subject cards with quick stats
  - Quick access buttons to individual subjects
- **SubjectDetail** (`src/pages/SubjectDetail.jsx`)
  - Detailed view of a specific subject
  - Current day goals and progress
  - Update form for accomplishments
  - Progress history

- **Analytics** (`src/pages/Analytics.jsx`)
  - Weekly/monthly progress charts
  - Subject performance comparison
  - Streak tracking
  - Time spent analysis

- **Settings** (`src/pages/Settings.jsx`)
  - Customize daily goals per subject
  - Profile management
  - Theme preferences
  - Data export/import

### 1.2 Components

#### Global Components

- **Navbar** (`src/components/Navbar.jsx`) - Navigation and branding
- **Sidebar** (`src/components/Sidebar.jsx`) - Side navigation menu
- **Layout** (`src/components/Layout.jsx`) - Wrapper for pages
- **Toast** (`src/components/Toast.jsx`) - Notification system
- **Modal** (`src/components/Modal.jsx`) - Reusable modal

#### Dashboard Components

- **SubjectCard** (`src/components/SubjectCard.jsx`) - Individual subject display
- **ProgressRing** (`src/components/ProgressRing.jsx`) - Circular progress indicator
- **DailyOverview** (`src/components/DailyOverview.jsx`) - Today's stats summary
- **QuickStats** (`src/components/QuickStats.jsx`) - Key metrics display

#### Subject Components

- **GoalBreakdown** (`src/components/GoalBreakdown.jsx`) - Display sub-goals
- **DailyUpdateForm** (`src/components/DailyUpdateForm.jsx`) - Input form
- **ProgressHistory** (`src/components/ProgressHistory.jsx`) - Past updates timeline
- **ProgressVisualizer** (`src/components/ProgressVisualizer.jsx`) - Visual progress display

#### Analytics Components

- **LineChart** (`src/components/charts/LineChart.jsx`) - Trend visualization
- **BarChart** (`src/components/charts/BarChart.jsx`) - Subject comparison
- **DonutChart** (`src/components/charts/DonutChart.jsx`) - Category breakdown
- **StatBox** (`src/components/StatBox.jsx`) - Key metric display

#### Settings Components

- **GoalSetter** (`src/components/GoalSetter.jsx`) - Goal configuration
- **ProfileForm** (`src/components/ProfileForm.jsx`) - User profile editing
- **ThemeSelector** (`src/components/ThemeSelector.jsx`) - Theme customization

### 1.3 Directory Structure

```
src/
├── components/
│   ├── charts/
│   │   ├── LineChart.jsx
│   │   ├── BarChart.jsx
│   │   └── DonutChart.jsx
│   ├── Navbar.jsx
│   ├── Sidebar.jsx
│   ├── Layout.jsx
│   ├── Toast.jsx
│   ├── Modal.jsx
│   ├── SubjectCard.jsx
│   ├── ProgressRing.jsx
│   ├── DailyOverview.jsx
│   ├── QuickStats.jsx
│   ├── GoalBreakdown.jsx
│   ├── DailyUpdateForm.jsx
│   ├── ProgressHistory.jsx
│   ├── ProgressVisualizer.jsx
│   ├── GoalSetter.jsx
│   ├── ProfileForm.jsx
│   ├── ThemeSelector.jsx
│   └── StatBox.jsx
├── pages/
│   ├── Dashboard.jsx
│   ├── SubjectDetail.jsx
│   ├── Analytics.jsx
│   ├── Settings.jsx
│   └── NotFound.jsx
├── services/
│   ├── api.js
│   ├── auth.js
│   └── storage.js
├── hooks/
│   ├── useSubjects.js
│   ├── useProgress.js
│   ├── useAuth.js
│   └── useTheme.js
├── utils/
│   ├── constants.js
│   ├── formatters.js
│   ├── validators.js
│   └── helpers.js
├── assets/
│   ├── styles/
│   │   ├── index.css
│   │   ├── colors.css
│   │   └── typography.css
│   └── images/
├── context/
│   ├── AuthContext.jsx
│   ├── ThemeContext.jsx
│   └── DataContext.jsx
├── App.jsx
└── index.js
```

---

## 2. BACKEND STRUCTURE (Python - Flask/FastAPI)

### 2.1 Database Schema

#### Users Table

```
id (PK)
username (UNIQUE)
email (UNIQUE)
password_hash
created_at
updated_at
theme_preference
```

#### Subjects Table

```
id (PK)
user_id (FK)
name (Maths, English, etc.)
emoji
description
color
created_at
```

#### Goals Table

```
id (PK)
subject_id (FK)
goal_name (e.g., "Questions", "New Words")
daily_target (int)
target_type (enum: questions, topics, concepts, words)
order (int)
created_at
```

#### Daily Progress Table

```
id (PK)
user_id (FK)
subject_id (FK)
date (DATE)
goal_id (FK)
completed_count (int)
notes (text)
created_at
updated_at
```

#### Progress History Table

```
id (PK)
user_id (FK)
subject_id (FK)
date (DATE)
daily_progress_json (JSON) - stores snapshot of all goals
overall_percentage (int)
streak_count (int)
created_at
```

### 2.2 API Endpoints

#### Authentication

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile

#### Subjects

- `GET /api/subjects` - Get all subjects for user
- `POST /api/subjects` - Create new subject
- `GET /api/subjects/{id}` - Get specific subject
- `PUT /api/subjects/{id}` - Update subject
- `DELETE /api/subjects/{id}` - Delete subject

#### Goals

- `GET /api/subjects/{id}/goals` - Get goals for subject
- `POST /api/subjects/{id}/goals` - Create goal
- `PUT /api/goals/{id}` - Update goal
- `DELETE /api/goals/{id}` - Delete goal

#### Progress

- `GET /api/progress/today` - Get today's progress
- `GET /api/progress/{subject_id}?date=YYYY-MM-DD` - Get specific date progress
- `POST /api/progress/update` - Update progress
- `GET /api/progress/history?subject_id={id}&days=7` - Get historical data
- `GET /api/progress/analytics?period=week|month|all` - Get analytics data

#### Statistics

- `GET /api/stats/daily` - Daily statistics
- `GET /api/stats/weekly` - Weekly statistics
- `GET /api/stats/streak` - Current streak info
- `GET /api/stats/subject-performance` - Subject comparison data

### 2.3 Directory Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── subject.py
│   │   ├── goal.py
│   │   └── progress.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── subjects.py
│   │   ├── goals.py
│   │   ├── progress.py
│   │   └── stats.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── subject_service.py
│   │   ├── progress_service.py
│   │   └── stats_service.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── subject.py
│   │   ├── goal.py
│   │   └── progress.py
│   ├── middleware/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── error_handler.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── decorators.py
│   │   ├── validators.py
│   │   └── helpers.py
│   └── database/
│       ├── __init__.py
│       ├── db.py
│       └── migrations/
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_subjects.py
│   ├── test_progress.py
│   └── test_stats.py
├── requirements.txt
├── .env.example
└── run.py
```

---

## 3. VISUALIZATION IDEAS

### 3.1 Dashboard Visualizations

- **Circular Progress Ring**: Overall daily completion percentage (center of dashboard)
- **Subject Cards**: Mini progress bars for each subject with icons
- **Quick Stats**: 4-box layout showing:
  - Total tasks completed
  - Average daily progress
  - Current streak (days)
  - Best performing subject

### 3.2 Subject Detail Page

- **Goal Checklist**: Visual checklist for each sub-goal
- **Daily Progress Bar**: Horizontal progress bar per goal
- **Historical Timeline**: Recent updates with dates and accomplishments

### 3.3 Analytics Page

- **Line Chart**: 7-day trend of daily completion %
- **Bar Chart**: Subject-wise performance comparison
- **Donut Chart**: Today's task breakdown by subject
- **Heatmap**: Weekly completion heatmap (M-Su grid)
- **Stat Cards**: Key metrics (streak, best day, most completed)

### 3.4 Chart Technologies

- **Chart.js** with **react-chartjs-2**: Easy integration, responsive
- **D3.js** (alternative): For custom visualizations
- **Recharts**: React-native, declarative charting

---

## 4. USER INTERACTION FLOW

### 4.1 Daily User Journey

1. **Morning - User Opens App**
   - Lands on Dashboard
   - Sees today's overall progress (0% initially)
   - Views 5 subject cards with today's goals
   - Checks quick stats (streak, best subject, etc.)

2. **During Day - Subject Updates**
   - User clicks on a subject (e.g., Maths)
   - Redirected to SubjectDetail page
   - Sees 2-3 goals for the subject
   - Updates progress for each goal:
     - Input number of questions done
     - Optional notes
     - Click "Save"
   - Sees updated progress bar
   - Returns to dashboard (progress updated in real-time)

3. **Throughout Day - Progress Tracking**
   - Each time user updates, progress syncs across app
   - Dashboard shows cumulative progress
   - Toast notifications confirm updates
   - Visual feedback (animations, color changes)

4. **Evening - View Analytics**
   - User clicks Analytics
   - Sees weekly trend (improving/stable/declining)
   - Compares subject performance
   - Checks if on track for goals
   - Reviews historical data

5. **Customization (Anytime)**
   - User can go to Settings
   - Adjust daily goals per subject
   - Modify theme
   - Export/backup data

### 4.2 Goal Setting Flow

1. User goes to Settings
2. Selects "Customize Daily Goals"
3. For each subject:
   - Sees current goal targets
   - Can increase/decrease targets
   - Can reorder sub-goals
   - Changes apply next day
4. Saves and returns to dashboard

### 4.3 Weekly Review

- Every Sunday evening, user can:
  - View 7-day trend
  - See best day of the week
  - Compare to previous week
  - Identify weak subjects
  - Plan next week's focus

---

## 5. KEY FEATURES

### 5.1 Core Features

- ✅ User authentication (register/login)
- ✅ Subject management (CRUD)
- ✅ Goal management (customizable daily targets)
- ✅ Daily progress tracking (real-time updates)
- ✅ Visual progress indicators
- ✅ Historical data tracking
- ✅ Analytics and insights

### 5.2 Advanced Features

- 📊 Streak tracking (consecutive days completed)
- 📈 Performance trends
- 🎯 Goal notifications
- 🌙 Dark mode support
- 💾 Data export (CSV/JSON)
- 📱 Responsive design (mobile-friendly)
- 🔔 Progress reminders
- 📝 Notes and reflections

### 5.3 Data Insights

- Average completion rate
- Best/worst subjects
- Peak productivity hours
- Weekly patterns
- Monthly progress summary

---

## 6. TECHNOLOGY STACK SUMMARY

### Frontend

- **React 18+**: Component-based UI
- **Axios**: HTTP client for API calls
- **Chart.js + react-chartjs-2**: Data visualization
- **CSS3**: Modern styling with variables/animations
- **localStorage/sessionStorage**: Client-side caching

### Backend

- **Flask** or **FastAPI**: Web framework
- **SQLAlchemy**: ORM for database
- **PostgreSQL**: Relational database
- **JWT**: Authentication tokens
- **Marshmallow**: Data validation/serialization

### DevOps

- **Docker**: Containerization
- **GitHub**: Version control
- **Vercel/Netlify**: Frontend deployment
- **Heroku/AWS**: Backend deployment

---

## 7. IMPLEMENTATION ROADMAP

### Phase 1: MVP (Weeks 1-2)

- [ ] Frontend: Dashboard, SubjectCard, ProgressRing
- [ ] Backend: Database schema, Auth endpoints
- [ ] API: Progress CRUD endpoints
- [ ] Styling: Core CSS and responsive design

### Phase 2: Enhancement (Weeks 3-4)

- [ ] Analytics page with basic charts
- [ ] Settings page with goal customization
- [ ] Progress history tracking
- [ ] Streak system implementation

### Phase 3: Polish (Week 5)

- [ ] Advanced analytics (trends, heatmaps)
- [ ] Dark mode implementation
- [ ] Data export features
- [ ] Performance optimization

### Phase 4: Deployment (Week 6)

- [ ] Docker setup
- [ ] Environment configuration
- [ ] Frontend deployment
- [ ] Backend deployment
- [ ] Testing and QA

---

## 8. NOTES

### For Topics (Polity/Geography)

**Recommendation**: User-defined topics with pre-populated suggestions

- Allow users to create custom topics
- Provide quick-add templates
- Store as a "Topic" entity linked to subject
- Each topic has its own progress tracking

### Database Considerations

- Use transactions for consistency
- Implement soft deletes for data recovery
- Archive old data (>1 year) for performance
- Regular backups

### Security

- Hash passwords (bcrypt)
- Use HTTPS/TLS
- Validate all inputs
- Rate limit API endpoints
- Implement CORS properly

### Performance

- Implement pagination for large datasets
- Use database indexing on frequently queried fields
- Cache API responses on frontend
- Lazy load components/data
- Optimize images and assets

---

This plan provides a solid foundation for building a scalable, user-friendly study tracker application.
