# backend/app/routes/auth.py
from flask import request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from marshmallow import ValidationError
from app.routes import auth_bp
from app.schemas import UserSchema, UserRegisterSchema, UserLoginSchema
from app.services import UserService

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        schema = UserRegisterSchema()
        data = schema.load(request.get_json())
        
        user = UserService.register_user(data)
        
        response_schema = UserSchema()
        return jsonify({
            'message': 'User registered successfully',
            'user': response_schema.dump(user)
        }), 201
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        schema = UserLoginSchema()
        data = schema.load(request.get_json())
        
        user = UserService.get_user_by_username(data['username'])
        if not user or not user.check_password(data['password']):
            return jsonify({'error': 'Invalid username or password'}), 401
        
        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'user': UserSchema().dump(user)
        }), 200
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current user profile"""
    try:
        user_id = int(get_jwt_identity())
        user = UserService.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(UserSchema().dump(user)), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """Update user profile"""
    try:
        user_id = int(get_jwt_identity())
        data = request.get_json()
        
        user = UserService.update_user(user_id, data)
        return jsonify(UserSchema().dump(user)), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    """Logout user"""
    return jsonify({'message': 'Logout successful'}), 200
