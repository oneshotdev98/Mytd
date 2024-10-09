# Development commit 0
from uuid import UUID


def validate_uuid(uuid_string, **uuid_kwargs):

    try:
        val = UUID(uuid_string, **uuid_kwargs)
    except ValueError:
        return False
    return True
