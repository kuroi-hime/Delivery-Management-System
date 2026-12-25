from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4


class Permission(SQLModel, table=True):
    id: UUID = Field(
        default_factory=uuid4, # Génére automatiquement un identifiant unique
        primary_key=True,
    )
    code: str = Field(
        index=True,
        unique=True,
        nullable=False,
    )
    description: str|None = Field(
        default=None,
    )
    created_at: datetime = Field(
        default_factory=lambda:datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at: datetime|None = Field(
        default=None
    )
