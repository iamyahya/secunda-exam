import os
from typing import Annotated

from fastapi import Header, status
from fastapi.exceptions import HTTPException

API_KEY = os.getenv("API_KEY")


async def check_api_key(api_key: Annotated[str, Header()]):
    if api_key != API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return api_key
