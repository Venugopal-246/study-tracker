# backend/app/schemas/goal.py
from marshmallow import Schema, fields, validate

class GoalSchema(Schema):
    id = fields.Int(dump_only=True)
    subject_id = fields.Int(required=True)
    goal_name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    daily_target = fields.Int(required=True, validate=validate.Range(min=0))
    target_type = fields.Str(validate=validate.OneOf(['questions', 'words', 'concepts', 'topics']))
    order = fields.Int()
    created_at = fields.DateTime(dump_only=True)
