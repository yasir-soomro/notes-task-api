from datetime import datetime
from uuid import uuid4

DB_Notes = [
    {
        "id": uuid4(),
        "title": "Sample Note",
        "content": "This is a sample note.",
        "created_at": datetime.utcnow(),  # live datetime
        "updated_at": datetime.utcnow(),  # live datetime
    },
]
