from typing import Generator

from fastapi import Depends

from .database import engine
from sqlmodel import Session

from delivery_management_system.models.zone.repository import ZoneRepository
from delivery_management_system.models.zone.service import ZoneService


# la syntaxe est :Generator[YieldType, SendType, ReturnType]
def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session # fournit une valeur temporairement
        # et suspend l'exécution de la fonction.

def get_zone_repository(
    session: Session = Depends(get_session)
) -> ZoneRepository:
    return ZoneRepository(session)

def get_zone_service(
    zone_repository: ZoneRepository = Depends(get_zone_repository)
) -> ZoneService:
    return ZoneService(zone_repository)

