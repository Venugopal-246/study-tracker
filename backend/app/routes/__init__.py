# backend/app/routes/__init__.py
from flask import Blueprint

auth_bp = Blueprint('auth', __name__)
subjects_bp = Blueprint('subjects', __name__)
goals_bp = Blueprint('goals', __name__)
progress_bp = Blueprint('progress', __name__)
stats_bp = Blueprint('stats', __name__)

from app.routes import auth, subjects, goals, progress, stats
