from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash


class User:
    def __init__(self, id=None, username=None, email=None, password_hash=None,
                 theme_preference='light', created_at=None, updated_at=None, **_):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.theme_preference = theme_preference or 'light'
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    @classmethod
    def from_doc(cls, doc):
        return cls(**doc) if doc else None

    def to_doc(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'password_hash': self.password_hash,
            'theme_preference': self.theme_preference,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'theme_preference': self.theme_preference,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
