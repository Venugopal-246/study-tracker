from urllib.parse import urlparse

from pymongo import ASCENDING, MongoClient

client = None
database = None


def init_mongo(app):
    global client, database

    mongo_uri = app.config['MONGO_URI']
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    parsed = urlparse(mongo_uri)
    db_name = parsed.path.lstrip('/') or 'study_tracker'
    database = client[db_name]
    ensure_indexes()


def get_db():
    if database is None:
        raise RuntimeError('MongoDB has not been initialized')
    return database


def collection(name):
    return get_db()[name]


def next_id(name):
    result = collection('counters').find_one_and_update(
        {'_id': name},
        {'$inc': {'seq': 1}},
        upsert=True,
        return_document=True
    )
    return result['seq']


def ensure_indexes():
    collection('users').create_index([('username', ASCENDING)], unique=True)
    collection('users').create_index([('email', ASCENDING)], unique=True)
    collection('subjects').create_index([('user_id', ASCENDING)])
    collection('goals').create_index([('subject_id', ASCENDING)])
    collection('progress').create_index(
        [
            ('user_id', ASCENDING),
            ('subject_id', ASCENDING),
            ('goal_id', ASCENDING),
            ('date', ASCENDING)
        ],
        unique=True
    )
    collection('progress_history').create_index(
        [('user_id', ASCENDING), ('subject_id', ASCENDING), ('date', ASCENDING)],
        unique=True
    )
