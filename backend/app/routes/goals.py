from datetime import datetime

from flask import jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from marshmallow import ValidationError

from app.database import collection
from app.models import Goal
from app.routes import goals_bp
from app.schemas import GoalSchema
from app.services import SubjectService


@goals_bp.route('/<int:goal_id>', methods=['PUT'])
@jwt_required()
def update_goal(goal_id):
    """Update a goal"""
    try:
        user_id = int(get_jwt_identity())
        goal = Goal.from_doc(collection('goals').find_one({'id': int(goal_id)}))

        if not goal:
            return jsonify({'error': 'Goal not found'}), 404

        subject = SubjectService.get_subject_by_id(goal.subject_id, user_id)
        if not subject:
            return jsonify({'error': 'Unauthorized'}), 403

        schema = GoalSchema(partial=True)
        data = schema.load(request.get_json())
        updates = {key: value for key, value in data.items() if hasattr(goal, key)}
        if updates:
            updates['updated_at'] = datetime.utcnow()
            collection('goals').update_one({'id': int(goal_id)}, {'$set': updates})

        updated_goal = Goal.from_doc(collection('goals').find_one({'id': int(goal_id)}))
        return jsonify(updated_goal.to_dict()), 200
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@goals_bp.route('/<int:goal_id>', methods=['DELETE'])
@jwt_required()
def delete_goal(goal_id):
    """Delete a goal"""
    try:
        user_id = int(get_jwt_identity())
        goal = Goal.from_doc(collection('goals').find_one({'id': int(goal_id)}))

        if not goal:
            return jsonify({'error': 'Goal not found'}), 404

        subject = SubjectService.get_subject_by_id(goal.subject_id, user_id)
        if not subject:
            return jsonify({'error': 'Unauthorized'}), 403

        collection('goals').delete_one({'id': int(goal_id)})
        collection('progress').delete_many({'goal_id': int(goal_id), 'user_id': user_id})

        return jsonify({'message': 'Goal deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
