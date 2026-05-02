# backend/app/routes/progress.py
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from datetime import datetime
from app.routes import progress_bp
from app.schemas import ProgressSchema
from app.services import ProgressService
from app.services import SubjectService

@progress_bp.route('/today', methods=['GET'])
@jwt_required()
def get_today_progress():
    """Get today's progress for all subjects"""
    try:
        user_id = int(get_jwt_identity())
        from datetime import date
        progress = ProgressService.get_user_progress_for_date(user_id, date.today())
        
        # Return empty list if no progress found (this is not an error)
        if not progress:
            return jsonify([]), 200
            
        return jsonify(ProgressSchema(many=True).dump(progress)), 200
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@progress_bp.route('/daily', methods=['GET'])
@jwt_required()
def get_daily_progress():
    """Get progress for all subjects on a given date"""
    try:
        user_id = int(get_jwt_identity())
        date_str = request.args.get('date')
        target_date = datetime.fromisoformat(date_str).date() if date_str else None
        progress = ProgressService.get_user_progress_for_date(user_id, target_date)

        return jsonify(ProgressSchema(many=True).dump(progress)), 200
    except ValueError:
        return jsonify({'error': 'Invalid date format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@progress_bp.route('/<int:subject_id>', methods=['GET'])
@jwt_required()
def get_subject_progress(subject_id):
    """Get progress for a specific subject on a given date"""
    try:
        user_id = int(get_jwt_identity())
        
        # Verify user owns this subject
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        if not subject:
            return jsonify({'error': 'Subject not found'}), 404
        
        date_str = request.args.get('date')
        target_date = None
        if date_str:
            target_date = datetime.fromisoformat(date_str).date()
        
        progress = ProgressService.get_subject_progress_for_date(user_id, subject_id, target_date)
        
        return jsonify(ProgressSchema(many=True).dump(progress)), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@progress_bp.route('/update', methods=['POST'])
@jwt_required()
def update_progress():
    """Update progress for a goal"""
    try:
        user_id = int(get_jwt_identity())
        schema = ProgressSchema()
        data = schema.load(request.get_json())
        
        # Verify user owns this subject
        subject = SubjectService.get_subject_by_id(data['subject_id'], user_id)
        if not subject:
            return jsonify({'error': 'Subject not found'}), 404
        
        progress = ProgressService.update_or_create_progress(
            user_id=user_id,
            subject_id=data['subject_id'],
            goal_id=data['goal_id'],
            completed_count=data['completed_count'],
            notes=data.get('notes')
        )
        
        return jsonify(progress.to_dict()), 200
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@progress_bp.route('/reset-today', methods=['POST'])
@jwt_required()
def reset_today_progress():
    """Reset today's progress for the current user"""
    try:
        user_id = int(get_jwt_identity())
        deleted_count = ProgressService.reset_user_progress_for_date(user_id)

        return jsonify({
            'message': 'Today reset successfully',
            'deleted_count': deleted_count
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@progress_bp.route('/history', methods=['GET'])
@jwt_required()
def get_progress_history():
    """Get progress history for a subject"""
    try:
        user_id = int(get_jwt_identity())
        subject_id = request.args.get('subject_id', type=int)
        days = request.args.get('days', default=7, type=int)
        
        if not subject_id:
            return jsonify({'error': 'subject_id is required'}), 400
        
        # Verify user owns this subject
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        if not subject:
            return jsonify({'error': 'Subject not found'}), 404
        
        history = ProgressService.get_progress_history(user_id, subject_id, days)
        
        return jsonify([h.to_dict() for h in history]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
