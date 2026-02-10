# schemas/post_schema.py
from jsonschema import Draft202012Validator

post_schema = {
    "type": "object",
    "properties": {
        "userId": {"type": "number"},
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "id", "title", "body"],
    "additionalProperties": False
}

PostSchemaValidator = Draft202012Validator(post_schema)