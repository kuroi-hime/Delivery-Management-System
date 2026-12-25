from sqlmodel import Session, select

from delivery_management_system.models.permission.model import Permission
from delivery_management_system.core.registries.permissions import PERMISSIONS


class PermissionSeeder:
    @staticmethod
    def seed(session: Session) -> None:
        existing_permissions = session.exec(
            select(Permission.code)
        ).all()
        existing_codes = set(existing_permissions)
        new_permissions = [
            Permission(**permission)
            for permission in PERMISSIONS
            if permission["code"] not in existing_codes
        ]

        if not new_permissions:
            return

        session.add_all(new_permissions)
        session.commit()