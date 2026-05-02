# Development Guide - Study Tracker

## Phase 1: Project Setup (Completed)

### Scaffolding ✅

- [x] React project structure with CRA
- [x] Flask backend project structure
- [x] Database models and schemas
- [x] API endpoints (25+ endpoints)
- [x] Component library
- [x] Page components with mock data
- [x] Styling system with CSS variables

### Documentation ✅

- [x] ARCHITECTURE.md
- [x] README.md
- [x] QUICKSTART.md
- [x] Backend README
- [x] Frontend README

---

## Phase 2: Frontend-Backend Integration (Next)

### Priority 1: Connect APIs to Components

#### Step 1: Update Dashboard.jsx

```javascript
// Current: Uses mock data from constants.js
// Change to: Fetch from API on mount

useEffect(() => {
  const fetchProgress = async () => {
    const data = await progressAPI.getToday();
    setProgress(data);
  };
  fetchProgress();
}, []);
```

#### Step 2: Update SubjectDetail.jsx

```javascript
// Current: Uses mock data
// Change to: Fetch from progressAPI.getByDate()

useEffect(() => {
  const subjectId = params.id;
  const fetchProgress = async () => {
    const data = await progressAPI.getByDate(subjectId, selectedDate);
    setProgress(data);
  };
  fetchProgress();
}, [params.id, selectedDate]);
```

#### Step 3: Update Settings.jsx

```javascript
// Current: State management only
// Change to: Persist to backend via subjectsAPI.update()

const handleSaveGoals = async () => {
  for (const subject of updatedSubjects) {
    await subjectsAPI.update(subject.id, subject);
  }
  showToast("Goals updated", "success");
};
```

#### Step 4: Update Analytics.jsx

```javascript
// Current: Uses calculated mock data
// Change to: Fetch from statsAPI endpoints

useEffect(() => {
  const fetchStats = async () => {
    const daily = await statsAPI.getDaily();
    const trends = await statsAPI.getTrendData(7);
    setStats({ daily, trends });
  };
  fetchStats();
}, []);
```

### Priority 2: Add Authentication Pages

#### Create Login.jsx

- Username/password form
- Error handling
- Redirect to Dashboard on success
- Show registration link

#### Create Register.jsx

- Registration form with validation
- Password confirmation
- Error handling
- Redirect to Dashboard on success

#### Update App.jsx

- Add private route wrapper
- Redirect unauthenticated users to /login
- Verify JWT token on app mount

### Priority 3: Error Handling

#### Add Toast Notifications for:

- API errors
- Success messages
- Loading states
- Validation errors

#### Add Loading Spinners for:

- API calls
- Data fetching
- File uploads

---

## Phase 3: Testing & QA

### Backend Tests

```bash
# Create tests/
# - test_auth.py
# - test_subjects.py
# - test_progress.py
# - test_stats.py
# - test_services.py

pytest --cov=app
```

### Frontend Tests

```bash
# Create __tests__/
# - Dashboard.test.jsx
# - SubjectDetail.test.jsx
# - Analytics.test.jsx
# - useProgress.test.js
# - api.test.js

npm test -- --coverage
```

### E2E Tests

```bash
# Setup Cypress or Playwright
# Test full user workflows
# - Register → Login → Track Progress → View Analytics
```

---

## Phase 4: Deployment Preparation

### Docker Setup

```dockerfile
# Frontend Dockerfile
# Backend Dockerfile
# docker-compose.yml
```

### Environment Configuration

```
.env.development
.env.production
.env.test
```

### CI/CD Pipeline

```yaml
# .github/workflows/tests.yml
# .github/workflows/deploy.yml
```

---

## Development Checklist

### Before Committing Code

- [ ] Run tests: `npm test` (frontend) / `pytest` (backend)
- [ ] Check linting: `npm run lint`
- [ ] Update .env if needed
- [ ] Update documentation

### Before Merging to Main

- [ ] All tests passing
- [ ] No console errors
- [ ] Code reviewed
- [ ] Documentation updated

### Before Deployment

- [ ] Environment variables set correctly
- [ ] Database migrations applied
- [ ] Build succeeds: `npm run build`
- [ ] No hardcoded secrets in code

---

## API Integration Checklist

### For Each Component:

1. [ ] Identify required API endpoints
2. [ ] Check endpoint exists in api.js
3. [ ] Add loading state
4. [ ] Add error handling
5. [ ] Add success toast
6. [ ] Test with real data
7. [ ] Verify response structure

---

## File Organization

### Component Rule

```javascript
// Mandatory structure for components
Component/
├── Component.jsx         // Main component
├── Component.css         # Styles
├── Component.test.jsx    # Tests
└── index.js             # Export
```

### Service Rule

```javascript
// API service must follow this pattern
export const featureAPI = {
  getAll: () => api.get("/feature"),
  getById: (id) => api.get(`/feature/${id}`),
  create: (data) => api.post("/feature", data),
  update: (id, data) => api.put(`/feature/${id}`, data),
  delete: (id) => api.delete(`/feature/${id}`),
};
```

---

## Common Tasks

### Add New Subject Page

1. Create `src/pages/NewPage.jsx`
2. Add route in `App.jsx`
3. Add nav link in `Sidebar.jsx`
4. Style with `NewPage.css`
5. Import components and hooks
6. Call APIs via custom hooks

### Add New API Endpoint

1. Create route in `backend/app/routes/`
2. Create service method in `backend/app/services/`
3. Add model if needed in `backend/app/models/`
4. Create Marshmallow schema in `backend/app/schemas/`
5. Add to `api.js` in frontend
6. Call from component via custom hook

### Fix Bug

1. Reproduce in development
2. Check browser console
3. Check API response in Network tab
4. Add console.log() for debugging
5. Write test to verify fix
6. Update documentation if needed

---

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes
git add .
git commit -m "feat: description of change"

# Push to GitHub
git push origin feature/your-feature-name

# Create Pull Request
# Describe changes
# Link to issues
# Wait for review
# Merge to main
```

---

## Performance Tips

### Frontend

- Use React.memo() for expensive renders
- Lazy load pages with React.lazy()
- Optimize images
- Use useCallback() for event handlers
- Implement infinite scroll for large lists

### Backend

- Add database indexes
- Use query pagination
- Cache frequently accessed data
- Compress responses with GZIP
- Use connection pooling

---

## Security Checklist

### Frontend

- [ ] JWT stored securely (httpOnly cookie preferred)
- [ ] HTTPS enforced in production
- [ ] Input validation on forms
- [ ] No sensitive data in localStorage
- [ ] CORS configured properly

### Backend

- [ ] Passwords hashed with bcrypt
- [ ] JWT secrets strong and unique
- [ ] Rate limiting enabled
- [ ] Input validation and sanitization
- [ ] SQL injection prevention
- [ ] CORS origins whitelisted
- [ ] Error messages don't leak info

---

## Useful Commands

### Frontend

```bash
npm install              # Install dependencies
npm start               # Development server
npm test                # Run tests
npm run build           # Production build
npm run lint            # Check code quality
```

### Backend

```bash
pip install -r requirements.txt  # Install dependencies
python run.py                    # Development server
pytest                           # Run tests
flask shell                      # Database shell
python -m black .                # Format code
```

### Git

```bash
git status              # Check status
git log                 # View history
git branch -a           # List branches
git pull origin main    # Update main
git reset --hard        # Undo changes
```

---

## Debugging Guide

### Frontend

1. **Console Errors**: Check browser console (F12)
2. **API Issues**: Check Network tab for requests/responses
3. **State Issues**: Use React DevTools extension
4. **Performance**: Use Chrome DevTools Performance tab
5. **Styles**: Use DevTools Inspector

### Backend

1. **Database Issues**: Use `flask shell` to query
2. **API Issues**: Check server logs in terminal
3. **Authentication**: Verify JWT token format
4. **Errors**: Add print() statements for debugging
5. **Logs**: Check app.logger statements

---

## Resources

### Documentation

- [React Docs](https://react.dev)
- [Flask Docs](https://flask.palletsprojects.com)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org)
- [Axios Docs](https://axios-http.com)

### Tutorials

- [React Router v6](https://reactrouter.com/docs)
- [JWT Authentication](https://jwt.io/introduction)
- [REST API Design](https://restfulapi.net)

### Tools

- [Postman](https://www.postman.com) - API testing
- [VS Code](https://code.visualstudio.com) - Code editor
- [Git](https://git-scm.com) - Version control
- [Chrome DevTools](https://developer.chrome.com/docs/devtools) - Debugging

---

**Development Guide** - Version 1.0.0

Last Updated: 2024
