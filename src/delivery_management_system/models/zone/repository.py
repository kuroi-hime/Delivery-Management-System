import uuid
from typing import List
from sqlmodel import Session, select
from .model import Zone

class ZoneRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, zone: Zone) -> Zone:
        self.session.add(zone)
        self.session.flush()
        self.session.refresh(zone)
        return zone

    def update(self, new_zone: Zone) -> Zone:
        zone = self.session.merge(new_zone)
        self.session.flush()
        self.session.refresh(zone)
        return zone

    def delete(self, zone: Zone) -> None:
        self.session.delete(zone)
        self.session.flush()

    def get_by_id(self, id: uuid.UUID) -> Zone|None:
        return self.session.get(Zone, id)

    def get_by_name(self, nom: str) -> Zone|None:
        return self.session.get(Zone, nom)

    def get_by_code(self, code_postal: str) -> List[Zone]:
        statement = select(Zone).where(Zone.code_postal == code_postal)
        return list(self.session.exec(statement).all())
        # return self.session.get(Zone, code_postal)

    def get_all(self, offset: int|None, limit: int|None) -> List[Zone]:
        statement = select(Zone)
        if offset:
            statement = statement.offset(offset)
        if limit:
            statement = statement.limit(limit)

        return list(self.session.exec(statement).all())

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()