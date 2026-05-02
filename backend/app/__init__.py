# backend/app/__init__.py
from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS

jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    
    # Config
    from app.config import Config
    app.config.from_object(Config)
    
    # Extensions
    from app.database import init_mongo
    init_mongo(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)
    
    # Register blueprints
    from app.routes import auth_bp, subjects_bp, goals_bp, progress_bp, stats_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(subjects_bp, url_prefix='/api/subjects')
    app.register_blueprint(goals_bp, url_prefix='/api/goals')
    app.register_blueprint(progress_bp, url_prefix='/api/progress')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')
    
    @app.route('/', methods=['GET'])
    def index():
        return {'status': 'ok', 'message': 'Study Tracker API is running'}, 200

    @app.route('/api/health', methods=['GET'])
    def health_check():
        return {'status': 'ok', 'message': 'Study Tracker API is running'}, 200
    
    return app
