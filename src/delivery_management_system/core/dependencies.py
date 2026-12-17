from typing import Generator
from database import engine
from sqlmodel import Session

# la syntaxe est :Generator[YieldType, SendType, ReturnType]
def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session # fournit une valeur temporairement
        # et suspend l'exécution de la fonction.

