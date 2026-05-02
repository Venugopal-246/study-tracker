# Study Tracker Frontend - Setup & Component Guide

## Overview

React 18 SPA with React Router, Axios HTTP client, and Recharts visualization. Features responsive design with light/dark theme support.

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Start Development Server

```bash
npm start
```

Frontend runs at: **http://localhost:3000**

### 3. Build for Production

```bash
npm run build
```

## Project Structure

```
src/
├── components/           # Reusable components
│   ├── Navbar.jsx       # Header with theme toggle
│   ├── Sidebar.jsx      # Navigation menu
│   ├── Layout.jsx       # Main layout wrapper
│   ├── SubjectCard.jsx  # Subject display card
│   ├── ProgressRing.jsx # Circular progress indicator
│   ├── DailyOverview.jsx # Daily summary
│   ├── Toast.jsx        # Notification component
│   ├── Modal.jsx        # Modal dialog
│   └── *.css            # Component styles
│
├── pages/               # Full page components
│   ├── Dashboard.jsx    # Main dashboard
│   ├── SubjectDetail.jsx # Subject tracking page
│   ├── Analytics.jsx    # Charts and analytics
│   ├── Settings.jsx     # User settings
│   └── *.css            # Page styles
│
├── services/
│   └── api.js          # Axios HTTP client
│
├── hooks/              # Custom React hooks
│   ├── useSubjects.js
│   ├── useProgress.js
│   ├── useTheme.js
│   └── useAuth.js
│
├── context/            # React Context providers
│   ├── AuthContext.js
│   ├── ThemeContext.js
│   └── DataContext.js
│
├── utils/              # Utility functions
│   ├── constants.js    # SUBJECTS data
│   └── helpers.js      # Helper functions
│
├── assets/             # Images, fonts
├── App.jsx            # Main app component
├── index.jsx          # Entry point
├── App.css            # Global styles
└── index.css          # Global styles
```

## Components

### Navbar

Header with theme toggle and user avatar.

```jsx
<Navbar user={user} onThemeToggle={toggleTheme} />
```

### Sidebar

Navigation menu with links to pages.

```jsx
<Sidebar />
```

### SubjectCard

Subject display with progress bars.

```jsx
<SubjectCard
  subject={subject}
  progress={progress}
  onViewDetails={() => navigate(`/subject/${subject.id}`)}
/>
```

### ProgressRing

Circular progress indicator.

```jsx
<ProgressRing progress={75} size={120} />
```

### DailyOverview

Daily summary with stats.

```jsx
<DailyOverview progress={75} lastUpdated={new Date()} />
```

### Modal

Reusable modal component.

```jsx
<Modal isOpen={isOpen} title="Edit Goal" onClose={onClose}>
  {/* Content */}
</Modal>
```

## Pages

### Dashboard

Main page showing overall progress and all subjects.

- Daily progress ring (circular indicator)
- Subject cards grid
- Quick action buttons

### SubjectDetail

Individual subject tracking page.

- Goal breakdown
- Progress bars per goal
- Update form
- History timeline

### Analytics

Data visualization and insights.

- 7-day trend chart
- Subject performance comparison
- Task distribution pie chart
- Key metrics

### Settings

User configuration page.

- Customize daily goals
- Theme selection
- Export/import data
- Clear all data

## Custom Hooks

### useSubjects()

```javascript
const {
  subjects,
  loading,
  error,
  createSubject,
  updateSubject,
  deleteSubject,
} = useSubjects();
```

### useProgress(subjectId, date)

```javascript
const { progress, loading, error, updateProgress } = useProgress(
  1,
  "2024-01-15",
);
```

### useTheme()

```javascript
const { theme, toggleTheme } = useTheme();
```

### useAuth()

```javascript
const { user, isAuthenticated, login, logout, register } = useAuth();
```

## Context Providers

### AuthContext

User authentication state

```javascript
const { user, setUser, isAuthenticated } = useContext(AuthContext);
```

### ThemeContext

Light/Dark theme state

```javascript
const { theme, setTheme } = useContext(ThemeContext);
```

### DataContext

Global data state (subjects, progress, stats)

```javascript
const { subjects, progress, stats } = useContext(DataContext);
```

## API Service

All HTTP requests through centralized Axios instance with JWT interceptor.

```javascript
import api, {
  authAPI,
  subjectsAPI,
  progressAPI,
  statsAPI,
} from "../services/api";

// Authentication
authAPI.register(data);
authAPI.login(data);
authAPI.logout();
authAPI.getProfile();

// Subjects
subjectsAPI.getAll();
subjectsAPI.getById(id);
subjectsAPI.create(data);

// Progress
progressAPI.getToday();
progressAPI.getByDate(subjectId, date);
progressAPI.update(data);
progressAPI.getHistory(subjectId, days);

// Stats
statsAPI.getDaily();
statsAPI.getWeekly();
statsAPI.getStreak();
statsAPI.getSubjectPerformance(days);
```

## Styling

### CSS Variables (Theme System)

```css
--primary-color: #6366f1 --secondary-color: #10b981 --accent-color: #f59e0b
  --danger-color: #ef4444 --text-primary: #1f2937 --text-secondary: #6b7280
  --background: #ffffff --surface: #f9fafb --border-color: #e5e7eb;
```

### Responsive Breakpoints

- **Mobile**: < 480px
- **Tablet**: 480px - 1024px
- **Desktop**: > 1024px

## Constants

### SUBJECTS Array

```javascript
{
  id: 1,
  name: "Maths",
  emoji: "📐",
  color: "#6366f1",
  goals: [
    { id: 1, target: 40, type: "questions" }
  ]
}
```

## Helpers

### calculateProgress(completed, target)

Calculate percentage of task completion.

### calculateOverallProgress(subjects, progress)

Calculate overall daily completion across all subjects.

### formatDate(date)

Format date for display.

### getStreakColor(days)

Get color based on streak count.

## Development Tips

### 1. Mock Data

Components use mock data from `constants.js`. To use real API:

```javascript
// From mock
const [progress, setProgress] = useState(MOCK_DATA);

// To real API
const { progress } = useProgress(subjectId);
```

### 2. Redux DevTools

Install Redux DevTools extension for better debugging.

### 3. Network Tab

Check browser DevTools Network tab to debug API calls.

### 4. Debugging

```javascript
// Add console logs
console.log("Progress:", progress);

// Use React DevTools extension
// Inspect component props and state
```

### 5. Hot Reload

Changes are automatically reflected. Press Ctrl+S to trigger reload if needed.

## Testing

### Unit Tests

```bash
npm test
```

### Test with Coverage

```bash
npm test -- --coverage
```

### Run Single Test File

```bash
npm test TestFile.test.jsx
```

## Build & Deployment

### Development Build

```bash
npm run build
```

Creates optimized production build in `build/` folder.

### Deployment Options

#### Vercel

```bash
npm install -g vercel
vercel
```

#### Netlify

```bash
npm run build
# Drag & drop 'build' folder to Netlify
```

#### GitHub Pages

```bash
npm run build
# Push 'build' folder to gh-pages branch
```

## Environment Variables

Create `.env` file in root:

```
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENV=development
```

Access in code:

```javascript
const apiUrl = process.env.REACT_APP_API_URL;
```

## Performance Optimization

- **Code Splitting**: Lazy load pages with React.lazy()
- **Memoization**: Use React.memo() for expensive components
- **Image Optimization**: Compress images and use proper formats
- **Bundle Analysis**: `npm run build && npm install -g serve && serve -s build`

## Common Issues & Solutions

| Issue              | Solution                                         |
| ------------------ | ------------------------------------------------ |
| Port 3000 in use   | `PORT=3001 npm start`                            |
| Module not found   | Delete node_modules and reinstall: `npm install` |
| CORS error         | Check backend CORS_ORIGINS setting               |
| API not responding | Verify backend server is running on port 5000    |
| Styling issues     | Clear cache: Ctrl+Shift+Delete in browser        |

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Scripts

```bash
npm start           # Development server
npm test            # Run tests
npm run build       # Production build
npm run eject       # Eject from create-react-app
```

## Resources

- [React Documentation](https://react.dev)
- [React Router](https://reactrouter.com)
- [Axios](https://axios-http.com)
- [Recharts](https://recharts.org)
- [Create React App](https://create-react-app.dev)

---

**Frontend Guide** - Version 1.0.0
