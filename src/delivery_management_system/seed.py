from sqlmodel import Session

from delivery_management_system.core.database import engine
from delivery_management_system.core.seeders.permissions import PermissionSeeder


def main():
    with Session(engine) as session:
        PermissionSeeder.seed(session)


if __name__ == "__main__":
    main()