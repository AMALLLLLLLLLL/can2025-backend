from fastapi import FastAPI, HTTPException, Query
from datetime import datetime
from typing import List, Optional
from src.models.match import Match
from src.services.match_service import get_matches
from fastapi.responses import JSONResponse

app = FastAPI(
    title="CAN 2025 Backend",
    description="API pour récupérer les informations sur les matchs de la CAN 2025",
    version="1.0.0"
)

@app.get("/api/matches", response_model=List[Match])
async def get_matches_endpoint(
    date: Optional[str] = Query(
        None, 
        description="Filtrer les matchs par date. Utilisez 'today' pour les matchs du jour ou une date au format YYYY-MM-DD"
    )
):
    """
    Récupérer la liste des matchs de la CAN 2025.
    
    - **date**: Paramètre optionnel pour filtrer les matchs
        - `today`: Récupère uniquement les matchs du jour
        - `YYYY-MM-DD`: Récupère les matchs d'une date spécifique
        - `None`: Récupère tous les matchs à venir
    
    Exemples:
    - `/api/matches` - Tous les matchs
    - `/api/matches?date=today` - Matchs du jour
    - `/api/matches?date=2025-01-15` - Matchs du 15 janvier 2025
    """
    try:
        matches = await get_matches(date)
        return matches
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur serveur : {str(e)}")

@app.get("/")
async def root():
    """
    Page d'accueil de l'API
    """
    return {
        "message": "Bienvenue sur l'API CAN 2025",
        "endpoints": {
            "matches": "/api/matches",
            "matches_today": "/api/matches?date=today",
            "docs": "/docs"
        }
    }