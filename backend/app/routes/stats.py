# backend/app/routes/stats.py
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.routes import stats_bp
from app.services import StatsService

@stats_bp.route('/daily', methods=['GET'])
@jwt_required()
def get_daily_stats():
    """Get daily statistics"""
    try:
        user_id = int(get_jwt_identity())
        stats = StatsService.calculate_daily_stats(user_id)
        
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@stats_bp.route('/weekly', methods=['GET'])
@jwt_required()
def get_weekly_stats():
    """Get weekly statistics"""
    try:
        user_id = int(get_jwt_identity())
        stats = StatsService.calculate_weekly_stats(user_id)
        
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@stats_bp.route('/monthly', methods=['GET'])
@jwt_required()
def get_monthly_stats():
    """Get monthly statistics"""
    try:
        user_id = int(get_jwt_identity())
        stats = StatsService.calculate_period_stats(user_id, 30)

        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@stats_bp.route('/streak', methods=['GET'])
@jwt_required()
def get_streak_info():
    """Get current streak information"""
    try:
        user_id = int(get_jwt_identity())
        stats = StatsService.calculate_streak(user_id)
        
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@stats_bp.route('/subject-performance', methods=['GET'])
@jwt_required()
def get_subject_performance():
    """Get subject performance stats"""
    try:
        user_id = int(get_jwt_identity())
        days = request.args.get('days', default=7, type=int)
        best_subject = StatsService.get_best_subject(user_id, days)
        
        return jsonify(best_subject), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@stats_bp.route('/trends', methods=['GET'])
@jwt_required()
def get_trend_data():
    """Get trend data for charting"""
    try:
        user_id = int(get_jwt_identity())
        days = request.args.get('days', default=7, type=int)
        stats = StatsService.calculate_period_stats(user_id, days)
        
        return jsonify({
            'period_days': days,
            'trend_data': stats['daily_stats'],
            'average': stats['average_percentage']
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
