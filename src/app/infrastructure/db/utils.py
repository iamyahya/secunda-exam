from uuid import UUID

from uuid_utils import uuid7 as uuid


def uuid7() -> UUID:
    return UUID(str(uuid()))
