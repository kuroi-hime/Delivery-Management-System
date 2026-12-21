from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict
from pydantic_extra_types.phone_numbers import PhoneNumber
import uuid


class UserCreate(BaseModel):
    prenom: str = Field(
        min_length=2,
        max_length=20,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    nom: str = Field(
        min_length=2,
        max_length=20,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    telephone: PhoneNumber

class UserUpdate(BaseModel):
    prenom: str|None = Field(
        default=None,
        max_length=20,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    nom: str|None = Field(
        default=None,
        max_length=20,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    telephone: PhoneNumber|None = Field(
        default=None,
    )

class UserResponse(BaseModel):
    # model_config pour permettre à sqlmodel de construire
    #à partir du model Zone
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID|None = Field(default=None)
    prenom: str
    nom: str
    telephone: PhoneNumber
    created_at: datetime
    updated_at: datetime