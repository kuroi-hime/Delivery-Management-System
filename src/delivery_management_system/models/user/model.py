import uuid
import datetime

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):

    id: uuid.UUID|None = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )
    prenom: str = Field(
        index=True,
    )
    nom: str = Field(
        index=True,
    )
    telephone: str = Field(
        index=True,
        unique=True,
    )
    created_at: datetime.datetime = Field(
        default_factory=datetime.datetime.now,
    )
    updated_at: datetime.datetime|None = Field(
        default=None
    )
