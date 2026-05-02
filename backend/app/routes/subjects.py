# backend/app/routes/subjects.py
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from app.routes import subjects_bp
from app.schemas import SubjectSchema
from app.services import SubjectService

@subjects_bp.route('', methods=['GET'])
@jwt_required()
def get_subjects():
    """Get all subjects for the current user"""
    try:
        user_id = int(get_jwt_identity())
        subjects = SubjectService.get_user_subjects(user_id)
        
        return jsonify(SubjectSchema(many=True).dump(subjects)), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('/<int:subject_id>', methods=['GET'])
@jwt_required()
def get_subject(subject_id):
    """Get a specific subject with its goals"""
    try:
        user_id = int(get_jwt_identity())
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        
        if not subject:
            return jsonify({'error': 'Subject not found'}), 404
        
        subject_data = subject.to_dict(include_goals=True)
        return jsonify(subject_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('/<int:subject_id>/with-goals', methods=['GET'])
@jwt_required()
def get_subject_with_goals(subject_id):
    """Get a specific subject with its goals"""
    try:
        user_id = int(get_jwt_identity())
        subject = SubjectService.get_subject_by_id(subject_id, user_id)

        if not subject:
            return jsonify({'error': 'Subject not found'}), 404

        return jsonify(subject.to_dict(include_goals=True)), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('', methods=['POST'])
@jwt_required()
def create_subject():
    """Create a new subject"""
    try:
        user_id = int(get_jwt_identity())
        schema = SubjectSchema()
        data = schema.load(request.get_json())
        
        subject = SubjectService.create_subject(user_id, data)
        
        return jsonify(SubjectSchema().dump(subject)), 201
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('/<int:subject_id>', methods=['PUT'])
@jwt_required()
def update_subject(subject_id):
    """Update a subject"""
    try:
        user_id = int(get_jwt_identity())
        schema = SubjectSchema(partial=True)
        data = schema.load(request.get_json())
        
        subject = SubjectService.update_subject(subject_id, user_id, data)
        
        return jsonify(SubjectSchema().dump(subject)), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('/<int:subject_id>', methods=['DELETE'])
@jwt_required()
def delete_subject(subject_id):
    """Delete a subject"""
    try:
        user_id = int(get_jwt_identity())
        SubjectService.delete_subject(subject_id, user_id)
        
        return jsonify({'message': 'Subject deleted successfully'}), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@subjects_bp.route('/<int:subject_id>/goals', methods=['GET'])
@jwt_required()
def get_subject_goals(subject_id):
    """Get goals for a specific subject"""
    try:
        user_id = int(get_jwt_identity())
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        
        if not subject:
            return jsonify({'error': 'Subject not found'}), 404
        
        goals = subject.goals
        return jsonify([g.to_dict() for g in goals]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
