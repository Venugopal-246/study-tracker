# Quick Start Guide

## 🚀 5-Minute Quick Start

### 1. Clone and Setup Frontend

```bash
cd c:\Users\Venugopal6365\Desktop\tracker
npm install
npm start
```

Frontend will run at: **http://localhost:3000**

### 2. Setup Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate on Windows
pip install -r requirements.txt
```

3. Create `.env` file:

```bash
cp .env.example .env
```

4. Run backend:

```bash
python run.py
```

Backend will run at: **http://localhost:5000**

---

## 📚 Key Features

### Dashboard

- ✅ Overall daily progress (circular progress ring)
- ✅ Individual subject cards with mini progress bars
- ✅ Quick action buttons
- ✅ Today's date display

### Subject Detail

- ✅ Detailed goal breakdown
- ✅ Progress bars for each sub-goal
- ✅ Update form to log accomplishments
- ✅ Update history timeline

### Analytics

- 📊 7-day trend chart
- 📊 Subject performance comparison
- 📊 Task distribution pie chart
- 📌 AI insights and recommendations

### Settings

- ⚙️ Customize daily goals
- ⚙️ Theme switcher (Light/Dark)
- ⚙️ Data export/import
- ⚙️ User preferences

---

## 📂 Project Structure

```
tracker/
├── src/                          # React source
│   ├── components/               # Reusable components
│   │   ├── Layout.jsx
│   │   ├── Navbar.jsx
│   │   ├── Sidebar.jsx
│   │   ├── SubjectCard.jsx
│   │   ├── ProgressRing.jsx
│   │   └── Toast.jsx
│   ├── pages/                    # Full pages
│   │   ├── Dashboard.jsx
│   │   ├── SubjectDetail.jsx
│   │   ├── Analytics.jsx
│   │   └── Settings.jsx
│   ├── services/                 # API calls
│   │   └── api.js
│   ├── hooks/                    # Custom hooks
│   │   ├── useSubjects.js
│   │   ├── useProgress.js
│   │   └── useTheme.js
│   ├── utils/                    # Utility functions
│   │   ├── constants.js
│   │   └── helpers.js
│   └── App.jsx                   # Main app
│
├── backend/
│   ├── app/
│   │   ├── models/               # Database models
│   │   │   ├── user.py
│   │   │   ├── subject.py
│   │   │   ├── goal.py
│   │   │   ├── progress.py
│   │   │   └── progress_history.py
│   │   ├── routes/               # API endpoints
│   │   │   ├── auth.py
│   │   │   ├── subjects.py
│   │   │   ├── goals.py
│   │   │   ├── progress.py
│   │   │   └── stats.py
│   │   ├── services/             # Business logic
│   │   │   ├── user_service.py
│   │   │   ├── subject_service.py
│   │   │   ├── progress_service.py
│   │   │   └── stats_service.py
│   │   └── config.py
│   └── requirements.txt
```

---

## 🔑 Default Subjects & Goals

| Subject       | Goals                              |
| ------------- | ---------------------------------- |
| **Maths**     | 40 questions                       |
| **English**   | 3 words + 1 concept + 10 questions |
| **Reasoning** | 40 questions                       |
| **Polity**    | 1 topic + 10 questions             |
| **Geography** | 1 topic + 10 questions             |

---

## 🔐 Authentication

### Register

```bash
POST http://localhost:5000/api/auth/register
{
  "username": "student123",
  "email": "student@example.com",
  "password": "password123",
  "password_confirm": "password123"
}
```

### Login

```bash
POST http://localhost:5000/api/auth/login
{
  "username": "student123",
  "password": "password123"
}
```

Response includes: `access_token` (use in Authorization header)

---

## 📊 API Endpoints

### Progress

- `GET /api/progress/today` - Today's progress
- `POST /api/progress/update` - Update progress
- `GET /api/progress/{subject_id}` - Subject progress
- `GET /api/progress/history` - Progress history

### Stats

- `GET /api/stats/daily` - Daily statistics
- `GET /api/stats/weekly` - Weekly statistics
- `GET /api/stats/streak` - Current streak
- `GET /api/stats/subject-performance` - Best subject

### Subjects

- `GET /api/subjects` - All subjects
- `GET /api/subjects/{id}` - Subject details
- `POST /api/subjects` - Create subject
- `PUT /api/subjects/{id}` - Update subject
- `DELETE /api/subjects/{id}` - Delete subject

---

## 🎨 Customization

### Colors (in src/utils/constants.js)

```javascript
--primary-color: #6366f1
--secondary-color: #10b981
--accent-color: #f59e0b
--danger-color: #ef4444
```

### Goals (in backend/app/services/subject_service.py)

Edit `create_default_subjects()` to change default goals

---

## 🐛 Debugging

### Frontend

- Open Chrome DevTools (F12)
- Check Console for errors
- Check Network tab for API calls

### Backend

- Check terminal for Flask logs
- Use `FLASK_ENV=development` for debug mode
- Add print statements for debugging

---

## 📱 Responsive Design

- ✅ Desktop (1400px+)
- ✅ Tablet (768px - 1400px)
- ✅ Mobile (480px - 768px)

---

## 🚀 Next Steps

1. **Frontend Only** → Mock data works, no backend needed
2. **Full Stack** → Backend API + Database (Recommended)
3. **Deploy** → Frontend to Vercel, Backend to Railway/Heroku

---

## 📝 Notes

- Default SQLite database created automatically
- Use `flask shell` for database access
- JWT tokens expire after 24 hours
- All dates are stored in ISO format (YYYY-MM-DD)

---

## 🆘 Common Issues

| Issue            | Solution                               |
| ---------------- | -------------------------------------- |
| CORS Error       | Check `CORS_ORIGINS` in backend `.env` |
| Port 3000 in use | Change port: `PORT=3001 npm start`     |
| Port 5000 in use | Change port in `run.py`                |
| DB locked        | Delete `study_tracker.db` and restart  |
| JWT error        | Clear localStorage and login again     |

---

**🎯 Start tracking your study progress now!**
