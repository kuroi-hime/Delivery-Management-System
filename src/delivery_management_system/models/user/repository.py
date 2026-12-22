from sqlmodel import Session, select

from delivery_management_system.models.user.model import User


class UserRepository:
    def __init__(self, session:Session):
        self.session = session

    def add(self, user:User)->User:
        self.session.add(user)
        self.session.flush()
        self.session.refresh(user)
        return user

    def update(self, new_user:User)->User:
        user = self.session.merge(new_user)
        self.session.flush()
        self.session.refresh(user)
        return user

    def delete(self, user:User)->None:
        self.session.delete(user)
        self.session.flush()

    def get_by_name(self, nom:str|None=None, prenom:str|None=None)->list[User]:
        statement = select(User)
        if nom:
            statement = statement.where(User.nom==nom)
        if prenom:
            statement = statement.where(User.prenom==prenom)
        return list(self.session.exec(statement).all())

    def get_by_phone(self, phone:str)->User|None:
        statement = select(User).where(User.telephone==phone)
        return self.session.exec(statement).one_or_none()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()