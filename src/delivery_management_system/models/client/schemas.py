from pydantic import EmailStr, Field

from delivery_management_system.models.user.schema import (
    UserCreate,
    UserUpdate,
    UserResponse,
)

VILLE_PATTERN = r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"


class ClientCreate(UserCreate):
    email: EmailStr
    adresse: str = Field(
        min_length=5,
        max_length=200,
    )
    ville: str = Field(
        min_length=2,
        max_length=50,
        pattern=VILLE_PATTERN,
    )


class ClientUpdate(UserUpdate):
    email: EmailStr | None = Field(
        default=None,
    )
    adresse: str | None = Field(
        default=None,
        max_length=200,
    )
    ville: str | None = Field(
        default=None,
        max_length=50,
        pattern=VILLE_PATTERN,
    )


class ClientResponse(UserResponse):
    email: str
    adresse: str
    ville: str
