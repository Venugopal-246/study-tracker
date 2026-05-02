# backend/app/schemas/progress.py
from marshmallow import Schema, fields, validate

class ProgressSchema(Schema):
    id = fields.Int(dump_only=True)
    user_id = fields.Int(dump_only=True)
    subject_id = fields.Int(required=True)
    date = fields.Str()  # Date stored as ISO string
    goal_id = fields.Int(required=True)
    completed_count = fields.Int(required=True, validate=validate.Range(min=0))
    notes = fields.Str()
    created_at = fields.Str(dump_only=True)  # ISO string format
    updated_at = fields.Str(dump_only=True)  # ISO string format
