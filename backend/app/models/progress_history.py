from datetime import date, datetime

from app.models.progress import date_to_str


class ProgressHistory:
    def __init__(self, id=None, user_id=None, subject_id=None, date=None,
                 daily_progress_json=None, overall_percentage=0,
                 streak_count=0, created_at=None, **_):
        self.id = id
        self.user_id = user_id
        self.subject_id = subject_id
        self.date = date_to_str(date)
        self.daily_progress_json = daily_progress_json or []
        self.overall_percentage = overall_percentage or 0
        self.streak_count = streak_count or 0
        self.created_at = created_at or datetime.utcnow()

    @classmethod
    def from_doc(cls, doc):
        return cls(**doc) if doc else None

    def to_doc(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'subject_id': self.subject_id,
            'date': self.date,
            'daily_progress_json': self.daily_progress_json,
            'overall_percentage': self.overall_percentage,
            'streak_count': self.streak_count,
            'created_at': self.created_at
        }

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'subject_id': self.subject_id,
            'date': self.date,
            'daily_progress_json': self.daily_progress_json,
            'overall_percentage': self.overall_percentage,
            'streak_count': self.streak_count,
            'created_at': self.created_at.isoformat()
        }
