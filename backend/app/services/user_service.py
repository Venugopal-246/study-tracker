from datetime import datetime

from marshmallow import ValidationError
from pymongo.errors import DuplicateKeyError

from app.database import collection, next_id
from app.models import User
from app.services.subject_service import SubjectService


class UserService:
    @staticmethod
    def register_user(data):
        if collection('users').find_one({'username': data['username']}):
            raise ValidationError({'username': 'Username already exists'})
        if collection('users').find_one({'email': data['email']}):
            raise ValidationError({'email': 'Email already exists'})

        now = datetime.utcnow()
        user = User(
            id=next_id('users'),
            username=data['username'],
            email=data['email'],
            created_at=now,
            updated_at=now
        )
        user.set_password(data['password'])

        try:
            collection('users').insert_one(user.to_doc())
        except DuplicateKeyError as exc:
            raise ValidationError({'username': 'Username or email already exists'}) from exc

        SubjectService.create_default_subjects(user.id)
        return user

    @staticmethod
    def get_user_by_username(username):
        return User.from_doc(collection('users').find_one({'username': username}))

    @staticmethod
    def get_user_by_id(user_id):
        return User.from_doc(collection('users').find_one({'id': int(user_id)}))

    @staticmethod
    def update_user(user_id, data):
        user_id = int(user_id)
        user = UserService.get_user_by_id(user_id)
        if not user:
            raise ValueError('User not found')

        updates = {}
        if 'theme_preference' in data:
            updates['theme_preference'] = data['theme_preference']

        if updates:
            updates['updated_at'] = datetime.utcnow()
            collection('users').update_one({'id': user_id}, {'$set': updates})

        return UserService.get_user_by_id(user_id)
