from datetime import datetime


class Subject:
    def __init__(self, id=None, user_id=None, name=None, emoji='BOOK',
                 description=None, color='#6366f1', goals=None,
                 created_at=None, updated_at=None, **_):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.emoji = emoji or 'BOOK'
        self.description = description
        self.color = color or '#6366f1'
        self.goals = goals or []
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    @classmethod
    def from_doc(cls, doc):
        return cls(**doc) if doc else None

    def to_doc(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'emoji': self.emoji,
            'description': self.description,
            'color': self.color,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def to_dict(self, include_goals=False):
        data = {
            'id': self.id,
            'name': self.name,
            'emoji': self.emoji,
            'description': self.description,
            'color': self.color,
            'created_at': self.created_at.isoformat()
        }
        if include_goals:
            data['goals'] = [goal.to_dict() for goal in self.goals]
        return data
