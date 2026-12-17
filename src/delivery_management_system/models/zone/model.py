import uuid
from sqlmodel import Field, SQLModel


class Zone(SQLModel, table=True):

    id: uuid.UUID|None = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
    )
    nom: str = Field(
        unique=True,
        index=True
    )
    code_postal: str = Field(
        index=True
    )