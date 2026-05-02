from datetime import datetime

from app.database import collection, next_id
from app.models import Goal, Subject


class SubjectService:
    DEFAULT_SUBJECTS = [
        {
            'name': 'Maths',
            'emoji': 'SUM',
            'color': '#6366f1',
            'description': 'Mathematics',
            'goals': [
                {'goal_name': 'Questions', 'daily_target': 40, 'target_type': 'questions', 'order': 1}
            ]
        },
        {
            'name': 'English',
            'emoji': 'A',
            'color': '#10b981',
            'description': 'English Language',
            'goals': [
                {'goal_name': 'New Words', 'daily_target': 3, 'target_type': 'words', 'order': 1},
                {'goal_name': 'New Concepts', 'daily_target': 1, 'target_type': 'concepts', 'order': 2},
                {'goal_name': 'Concept Questions', 'daily_target': 10, 'target_type': 'questions', 'order': 3}
            ]
        },
        {
            'name': 'Reasoning',
            'emoji': 'R',
            'color': '#f59e0b',
            'description': 'Logical Reasoning',
            'goals': [
                {'goal_name': 'Questions', 'daily_target': 40, 'target_type': 'questions', 'order': 1}
            ]
        },
        {
            'name': 'Polity',
            'emoji': 'LAW',
            'color': '#ef4444',
            'description': 'Political Science',
            'goals': [
                {'goal_name': 'New Topics', 'daily_target': 1, 'target_type': 'topics', 'order': 1},
                {'goal_name': 'Topic Questions', 'daily_target': 10, 'target_type': 'questions', 'order': 2}
            ]
        },
        {
            'name': 'Geography',
            'emoji': 'GEO',
            'color': '#06b6d4',
            'description': 'Geography',
            'goals': [
                {'goal_name': 'New Topics', 'daily_target': 1, 'target_type': 'topics', 'order': 1},
                {'goal_name': 'Topic Questions', 'daily_target': 10, 'target_type': 'questions', 'order': 2}
            ]
        }
    ]

    @staticmethod
    def _goals_for_subject(subject_id):
        docs = collection('goals').find({'subject_id': int(subject_id)}).sort('order', 1)
        return [Goal.from_doc(doc) for doc in docs]

    @staticmethod
    def get_user_subjects(user_id):
        docs = collection('subjects').find({'user_id': int(user_id)}).sort('id', 1)
        subjects = [Subject.from_doc(doc) for doc in docs]
        for subject in subjects:
            subject.goals = SubjectService._goals_for_subject(subject.id)
        return subjects

    @staticmethod
    def get_subject_by_id(subject_id, user_id):
        subject = Subject.from_doc(collection('subjects').find_one({
            'id': int(subject_id),
            'user_id': int(user_id)
        }))
        if subject:
            subject.goals = SubjectService._goals_for_subject(subject.id)
        return subject

    @staticmethod
    def create_subject(user_id, data):
        now = datetime.utcnow()
        subject = Subject(
            id=next_id('subjects'),
            user_id=int(user_id),
            created_at=now,
            updated_at=now,
            **data
        )
        collection('subjects').insert_one(subject.to_doc())
        return subject

    @staticmethod
    def update_subject(subject_id, user_id, data):
        subject_id = int(subject_id)
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        if not subject:
            raise ValueError('Subject not found')

        updates = {key: value for key, value in data.items() if hasattr(subject, key)}
        if updates:
            updates['updated_at'] = datetime.utcnow()
            collection('subjects').update_one({'id': subject_id, 'user_id': int(user_id)}, {'$set': updates})

        return SubjectService.get_subject_by_id(subject_id, user_id)

    @staticmethod
    def delete_subject(subject_id, user_id):
        subject = SubjectService.get_subject_by_id(subject_id, user_id)
        if not subject:
            raise ValueError('Subject not found')

        subject_id = int(subject_id)
        collection('subjects').delete_one({'id': subject_id, 'user_id': int(user_id)})
        collection('goals').delete_many({'subject_id': subject_id})
        collection('progress').delete_many({'subject_id': subject_id, 'user_id': int(user_id)})
        collection('progress_history').delete_many({'subject_id': subject_id, 'user_id': int(user_id)})

    @staticmethod
    def create_default_subjects(user_id):
        user_id = int(user_id)
        if collection('subjects').count_documents({'user_id': user_id}) > 0:
            return

        for subject_data in SubjectService.DEFAULT_SUBJECTS:
            subject = SubjectService.create_subject(user_id, {
                'name': subject_data['name'],
                'emoji': subject_data['emoji'],
                'color': subject_data['color'],
                'description': subject_data['description']
            })

            for goal_data in subject_data['goals']:
                now = datetime.utcnow()
                goal = Goal(
                    id=next_id('goals'),
                    subject_id=subject.id,
                    created_at=now,
                    updated_at=now,
                    **goal_data
                )
                collection('goals').insert_one(goal.to_doc())
