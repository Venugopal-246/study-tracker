from datetime import date, timedelta
from functools import lru_cache

from app.database import collection
from app.models import Goal, Progress, Subject
from app.models.progress import date_to_str


class StatsService:
    # Cache for user subjects and goals to avoid repeated DB queries
    _user_cache = {}
    _cache_timestamp = {}
    CACHE_TTL = 60  # Cache for 60 seconds

    @staticmethod
    def _get_cached_user_data(user_id):
        """Get cached user subjects and goals"""
        import time
        user_id = int(user_id)
        current_time = time.time()
        
        if user_id not in StatsService._user_cache:
            StatsService._user_cache[user_id] = {
                'subjects': [],
                'goals': {}
            }
        
        cached = StatsService._user_cache[user_id]
        if 'subjects' not in cached or not cached['subjects']:
            # Fetch subjects
            subjects = [
                Subject.from_doc(doc)
                for doc in collection('subjects').find({'user_id': user_id}).sort('id', 1)
            ]
            cached['subjects'] = subjects
            
            # Fetch all goals for user in one query
            goals_by_subject = {}
            for subject in subjects:
                goals = [
                    Goal.from_doc(doc)
                    for doc in collection('goals').find({'subject_id': subject.id}).sort('order', 1)
                ]
                goals_by_subject[subject.id] = goals
            
            cached['goals'] = goals_by_subject
            StatsService._cache_timestamp[user_id] = current_time
        
        return cached

    @staticmethod
    def calculate_daily_stats(user_id, target_date=None):
        user_id = int(user_id)
        target_date = date_to_str(target_date)
        
        # Get cached data
        user_data = StatsService._get_cached_user_data(user_id)
        subjects = user_data['subjects']
        goals_by_subject = user_data['goals']
        
        # Fetch progress in one query
        progress_entries = [
            Progress.from_doc(doc)
            for doc in collection('progress').find({'user_id': user_id, 'date': target_date})
        ]

        stats = {
            'date': target_date,
            'total_goals': 0,
            'completed_goals': 0,
            'overall_percentage': 0,
            'subject_breakdown': {}
        }

        for subject in subjects:
            subject_goals = goals_by_subject.get(subject.id, [])
            subject_progress = [entry for entry in progress_entries if entry.subject_id == subject.id]
            subject_stats = {
                'name': subject.name,
                'total_tasks': 0,
                'completed_tasks': 0,
                'percentage': 0
            }

            for goal in subject_goals:
                target = goal.daily_target
                completed = sum(entry.completed_count for entry in subject_progress if entry.goal_id == goal.id)
                subject_stats['total_tasks'] += target
                subject_stats['completed_tasks'] += completed
                stats['total_goals'] += 1
                if completed >= target:
                    stats['completed_goals'] += 1

            if subject_stats['total_tasks'] > 0:
                subject_stats['percentage'] = int(
                    (subject_stats['completed_tasks'] / subject_stats['total_tasks']) * 100
                )

            stats['subject_breakdown'][subject.name] = subject_stats

        total_completed = sum(item['completed_tasks'] for item in stats['subject_breakdown'].values())
        total_target = sum(item['total_tasks'] for item in stats['subject_breakdown'].values())
        if total_target > 0:
            stats['overall_percentage'] = int((total_completed / total_target) * 100)

        return stats

    @staticmethod
    def calculate_weekly_stats(user_id):
        today = date.today()
        week_start = today - timedelta(days=today.weekday())
        daily_stats = [
            StatsService.calculate_daily_stats(user_id, week_start + timedelta(days=i))
            for i in range(7)
        ]
        return {
            'week_start': week_start.isoformat(),
            'daily_stats': daily_stats,
            'average_percentage': int(sum(s['overall_percentage'] for s in daily_stats) / 7) if daily_stats else 0
        }

    @staticmethod
    def calculate_period_stats(user_id, days):
        days = int(days)
        today = date.today()
        start_date = today - timedelta(days=days - 1)
        daily_stats = [
            StatsService.calculate_daily_stats(user_id, start_date + timedelta(days=i))
            for i in range(days)
        ]
        return {
            'period_days': days,
            'start_date': start_date.isoformat(),
            'end_date': today.isoformat(),
            'daily_stats': daily_stats,
            'average_percentage': int(sum(s['overall_percentage'] for s in daily_stats) / days) if daily_stats else 0
        }

    @staticmethod
    def calculate_streak(user_id):
        today = date.today()
        streak = 0
        current_date = today

        while True:
            daily_stats = StatsService.calculate_daily_stats(user_id, current_date)
            if daily_stats['overall_percentage'] >= 100:
                streak += 1
                current_date -= timedelta(days=1)
            else:
                break

        return {'current_streak': streak, 'last_update': today.isoformat()}

    @staticmethod
    def get_best_subject(user_id, days=7):
        user_id = int(user_id)
        start_date = (date.today() - timedelta(days=int(days))).isoformat()
        progress_entries = [
            Progress.from_doc(doc)
            for doc in collection('progress').find({'user_id': user_id, 'date': {'$gte': start_date}})
        ]

        subject_scores = {}
        for entry in progress_entries:
            subject_scores.setdefault(entry.subject_id, {'completed': 0, 'target': 0})
            subject_scores[entry.subject_id]['completed'] += entry.completed_count
            goal = Goal.from_doc(collection('goals').find_one({'id': entry.goal_id}))
            if goal:
                subject_scores[entry.subject_id]['target'] += goal.daily_target

        best_subject_id = None
        best_score = 0
        for subject_id, scores in subject_scores.items():
            if scores['target'] > 0:
                score = (scores['completed'] / scores['target']) * 100
                if score > best_score:
                    best_score = score
                    best_subject_id = subject_id

        if best_subject_id:
            subject = Subject.from_doc(collection('subjects').find_one({'id': best_subject_id}))
            return {'name': subject.name, 'score': best_score}

        return {'name': 'N/A', 'score': 0}
