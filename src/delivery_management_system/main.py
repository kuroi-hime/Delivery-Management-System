from fastapi import FastAPI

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