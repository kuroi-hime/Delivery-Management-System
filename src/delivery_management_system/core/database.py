from sqlalchemy.engine import URL
from sqlmodel import create_engine
from .config import get_settings

settings = get_settings()

db_url = URL.create(
    drivername=settings.database_driver,
    host=settings.database_host,
    port=settings.database_port,
    username=settings.database_user,
    password=settings.database_password,
    database=settings.database_name
)
# - Engine : représente le point d'accès à la base de données. Il gère les connexions.
# - Session : permet d'interagir avec la base de données : ajouter, modifier, supprimer et récupérer des données.
engine = create_engine(
    db_url,
    echo=settings.debug, # controle l'affichage des requêtes SQL
    # dans les logs.
    hide_parameters=True, # masque les valeurs des paramètres SQL
    # lorsqu'elles sont journalisées.
)


