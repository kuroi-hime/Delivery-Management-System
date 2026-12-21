from fastapi import FastAPI
from delivery_management_system.models.zone.router import router as zone_router
app = FastAPI()

"""
@ c'est un décorateur.
- @app : fait référence à notre application.
- .get() : indique qu'on déclare une route qui accepte 
une requête HTTP GET.
- "/" : représente le chemin (path) de cette route.
- async : Une fonction asynchrone permet d'utiliser await 
pour effectuer des opérations qui attendent une réponse 
sans bloquer le traitement des autres requêtes.
"""
@app.get("/")
def root():
    return {"message": "Hello from delivery-management-system!"}

app.include_router(zone_router)