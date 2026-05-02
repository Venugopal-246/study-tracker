# Deploying to Render.com

This guide explains how to deploy the Flask backend to Render.com.

## Prerequisites

1. A [Render.com](https://render.com) account
2. Your MongoDB Atlas connection string (you need to whitelist Render's IPs or use 0.0.0.0/0)

## Environment Variables

You'll need to set these environment variables in Render:

| Variable | Value | Description |
|----------|-------|-------------|
| `MONGO_URI` | `mongodb+srv://<username>:<password>@cluster<number>.ozvlsou.mongodb.net/?appName=Cluster1` | Your MongoDB Atlas connection string |
| `SECRET_KEY` | A random string (at least 32 characters) | Flask secret key for sessions |
| `JWT_SECRET_KEY` | A random string (at least 32 characters) | JWT token signing key |
| `PORT` | `10000` | Render assigns this automatically |

## Steps to Deploy Backend

### 1. Prepare Your Code

Ensure these files are in your `backend/` folder:
- `requirements.txt` (updated with gunicorn)
- `Procfile`
- `app/__init__.py`

### 2. Push to GitHub

Commit your changes and push to GitHub:

```bash
git add .
git commit -m "Add Render deployment config"
git push origin main
```

### 3. Create Web Service on Render

1. Log in to [Render Dashboard](https://dashboard.render.com)
2. Click **New +** → **Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `study-tracker-api`
   - **Root Directory**: `backend`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --bind 0.0.0.0:$PORT "app:create_app()"`
5. Click **Create Web Service**

### 4. Set Environment Variables

In the Render dashboard for your service:

1. Go to **Environment** tab
2. Add these secret environment variables:
   - `MONGO_URI` - Your MongoDB Atlas connection string
   - `SECRET_KEY` - Generate a secure random string
   - `JWT_SECRET_KEY` - Generate a secure random string

### 5. Deploy

Click **Deploy** to deploy your backend. The deployment will take a few minutes.

## Updating Frontend for Production

After deploying the backend:

1. Update the `REACT_APP_API_URL` in your frontend:
   - Set to your Render URL like: `https://study-tracker-api.onrender.com/api`
   
2. Rebuild and deploy the React app:
   ```bash
   npm run build
   ```
   
3. Deploy to Render or another static hosting service

## Troubleshooting

### 500 Internal Server Error
- Check the **Logs** tab in Render for error details
- Common issues: Missing environment variables, MongoDB connection issues

### MongoDB Connection Error
- Ensure your MongoDB Atlas allows connections from Render's IP addresses
- In MongoDB Atlas: Network Access → Add IP Address → 0.0.0.0/0

### CORS Issues
- The app already has CORS configured to allow all origins
- If you need to restrict it, update `CORS_ORIGINS` in config
