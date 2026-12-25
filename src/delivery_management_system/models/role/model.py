from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4

class Role(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
    )
    nom:str = Field(
        index=True,
        nullable=False,
        unique=True,
    )
    description: str|None = Field(
        default=None,
        nullable=True,
    )
    created_at: datetime = Field(
        default_factory=lambda :datetime.now(
            timezone.utc
        ),
        nullable=False,
    )
    updated_at: datetime|None = Field(
        default=None, # Donne directement une valeur par défaut
        nullable=True,
    )