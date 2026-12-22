import uuid
from sqlmodel import Field, Relationship, SQLModel

from delivery_management_system.models.user.model import User


class Client(SQLModel, table=True):
    id: uuid.UUID | None = Field(
        default=None,
        primary_key=True,
        foreign_key="user.id",
    )
    email: str = Field(
        index=True,
        unique=True,
    )
    adresse: str
    ville: str = Field(
        index=True,
    )
    user: User = Relationship(
        sa_relationship_kwargs={"lazy": "joined"},
    )
