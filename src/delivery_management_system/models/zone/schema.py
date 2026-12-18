from pydantic import BaseModel, Field, ConfigDict
import uuid


class ZoneCreate(BaseModel):
    nom: str = Field(
        min_length=2,
        max_length=50,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    code_postal: str = Field(
        min_length=5,
        max_length=5,
        pattern=r"^\d{5}$"
    )

class ZoneUpdate(BaseModel):
    nom: str|None = Field(
        default=None,
        max_length=50,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*$"
    )
    code_postal: str|None = Field(
        default=None,
        max_length=5,
        pattern=r"^\d{5}$"
    )

class ZoneResponse(BaseModel):
    # model_config pour permettre à sqlmodel de construire
    #à partir du model Zone
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID|None = Field(default=None)
    nom: str
    code_postal: str