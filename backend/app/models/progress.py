from datetime import date, datetime


def date_to_str(value):
    if value is None:
        return date.today().isoformat()
    if isinstance(value, str):
        return value
    return value.isoformat()


class Progress:
    def __init__(self, id=None, user_id=None, subject_id=None, date=None,
                 goal_id=None, completed_count=0, notes=None, created_at=None,
                 updated_at=None, **_):
        self.id = id
        self.user_id = user_id
        self.subject_id = subject_id
        self.date = date_to_str(date)
        self.goal_id = goal_id
        self.completed_count = completed_count or 0
        self.notes = notes
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    @classmethod
    def from_doc(cls, doc):
        return cls(**doc) if doc else None

    def to_doc(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'subject_id': self.subject_id,
            'date': self.date,
            'goal_id': self.goal_id,
            'completed_count': self.completed_count,
            'notes': self.notes,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'subject_id': self.subject_id,
            'date': self.date,
            'goal_id': self.goal_id,
            'completed_count': self.completed_count,
            'notes': self.notes,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
