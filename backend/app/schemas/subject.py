# backend/app/schemas/subject.py
from marshmallow import Schema, fields, validate

class SubjectSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    emoji = fields.Str(validate=validate.Length(max=10))
    description = fields.Str()
    color = fields.Str(validate=validate.Regexp(r'^#[0-9a-fA-F]{6}$'))
    created_at = fields.DateTime(dump_only=True)
    goals = fields.Nested('GoalSchema', many=True, dump_only=True)

class SubjectWithGoalsSchema(SubjectSchema):
    goals = fields.Nested('GoalSchema', many=True)
