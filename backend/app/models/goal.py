from datetime import datetime


class Goal:
    def __init__(self, id=None, subject_id=None, goal_name=None, daily_target=0,
                 target_type='questions', order=0, created_at=None,
                 updated_at=None, **_):
        self.id = id
        self.subject_id = subject_id
        self.goal_name = goal_name
        self.daily_target = daily_target or 0
        self.target_type = target_type or 'questions'
        self.order = order or 0
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    @classmethod
    def from_doc(cls, doc):
        return cls(**doc) if doc else None

    def to_doc(self):
        return {
            'id': self.id,
            'subject_id': self.subject_id,
            'goal_name': self.goal_name,
            'daily_target': self.daily_target,
            'target_type': self.target_type,
            'order': self.order,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def to_dict(self):
        return {
            'id': self.id,
            'subject_id': self.subject_id,
            'goal_name': self.goal_name,
            'daily_target': self.daily_target,
            'target_type': self.target_type,
            'order': self.order,
            'created_at': self.created_at.isoformat()
        }
