from datetime import date, datetime

from app.database import collection, next_id
from app.models import Goal, Progress, ProgressHistory
from app.models.progress import date_to_str


class ProgressService:
    @staticmethod
    def get_user_progress_for_date(user_id, target_date=None):
        query = {'user_id': int(user_id), 'date': date_to_str(target_date)}
        return [Progress.from_doc(doc) for doc in collection('progress').find(query).sort('id', 1)]

    @staticmethod
    def get_subject_progress_for_date(user_id, subject_id, target_date=None):
        query = {
            'user_id': int(user_id),
            'subject_id': int(subject_id),
            'date': date_to_str(target_date)
        }
        return [Progress.from_doc(doc) for doc in collection('progress').find(query).sort('id', 1)]

    @staticmethod
    def update_or_create_progress(user_id, subject_id, goal_id, completed_count, notes=None):
        user_id = int(user_id)
        subject_id = int(subject_id)
        goal_id = int(goal_id)
        target_date = date.today().isoformat()
        now = datetime.utcnow()
        query = {
            'user_id': user_id,
            'subject_id': subject_id,
            'goal_id': goal_id,
            'date': target_date
        }
        existing = collection('progress').find_one(query)

        if existing:
            collection('progress').update_one(query, {
                '$set': {
                    'completed_count': completed_count,
                    'notes': notes,
                    'updated_at': now
                }
            })
            progress = Progress.from_doc(collection('progress').find_one(query))
        else:
            progress = Progress(
                id=next_id('progress'),
                user_id=user_id,
                subject_id=subject_id,
                goal_id=goal_id,
                date=target_date,
                completed_count=completed_count,
                notes=notes,
                created_at=now,
                updated_at=now
            )
            collection('progress').insert_one(progress.to_doc())

        ProgressService._upsert_subject_daily_snapshot(user_id, subject_id, target_date)
        return progress

    @staticmethod
    def reset_user_progress_for_date(user_id, target_date=None):
        user_id = int(user_id)
        target_date = date_to_str(target_date)
        deleted = collection('progress').delete_many({'user_id': user_id, 'date': target_date})
        collection('progress_history').delete_many({'user_id': user_id, 'date': target_date})
        return deleted.deleted_count

    @staticmethod
    def get_progress_history(user_id, subject_id, days=7):
        docs = collection('progress_history').find({
            'user_id': int(user_id),
            'subject_id': int(subject_id)
        }).sort('date', -1).limit(int(days))
        return [ProgressHistory.from_doc(doc) for doc in docs]

    @staticmethod
    def record_daily_snapshot(user_id, subject_id, daily_progress_json, overall_percentage, streak_count):
        history = ProgressHistory(
            id=next_id('progress_history'),
            user_id=int(user_id),
            subject_id=int(subject_id),
            date=date.today().isoformat(),
            daily_progress_json=daily_progress_json,
            overall_percentage=overall_percentage,
            streak_count=streak_count
        )
        collection('progress_history').insert_one(history.to_doc())
        return history

    @staticmethod
    def _upsert_subject_daily_snapshot(user_id, subject_id, target_date):
        query = {
            'user_id': int(user_id),
            'subject_id': int(subject_id),
            'date': date_to_str(target_date)
        }
        progress_entries = [
            Progress.from_doc(doc)
            for doc in collection('progress').find(query).sort('id', 1)
        ]
        goals = [
            Goal.from_doc(doc)
            for doc in collection('goals').find({'subject_id': int(subject_id)})
        ]

        total_target = sum(goal.daily_target for goal in goals)
        total_completed = sum(entry.completed_count for entry in progress_entries)
        overall_percentage = int((total_completed / total_target) * 100) if total_target > 0 else 0
        snapshot = [
            {'goal_id': entry.goal_id, 'completed_count': entry.completed_count}
            for entry in progress_entries
        ]

        existing = collection('progress_history').find_one(query)
        if existing:
            collection('progress_history').update_one(query, {
                '$set': {
                    'daily_progress_json': snapshot,
                    'overall_percentage': overall_percentage
                }
            })
        else:
            history = ProgressHistory(
                id=next_id('progress_history'),
                user_id=int(user_id),
                subject_id=int(subject_id),
                date=date_to_str(target_date),
                daily_progress_json=snapshot,
                overall_percentage=overall_percentage,
                streak_count=0
            )
            collection('progress_history').insert_one(history.to_doc())
