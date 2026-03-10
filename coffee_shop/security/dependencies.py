from typing import Annotated

from fastapi import Depends
from fastapi.security.http import HTTPAuthorizationCredentials, HTTPBearer

from coffee_shop.users.models import User

SecuritySchema = HTTPBearer(auto_error=False)


async def authenticate(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None, Depends(SecuritySchema)
    ],
) -> User | None: ...


type AuthUser = Annotated[User | None, Depends(authenticate)]
