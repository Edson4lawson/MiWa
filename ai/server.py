"""
MiWa AI Core — Serveur FastAPI Principal
Expose les endpoints de planification et d'accès aux données
"""
import os
import sys
import logging
from typing import List, Dict, Optional
from fastapi import FastAPI, Body, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Ajouter le chemin courant au PATH de Python pour permettre les imports de modules locaux
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.connection import test_connection
from core.planner import MiWaUnifiedPlanner

# Charger les variables d'environnement
load_dotenv()

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("miwa.server")

app = FastAPI(
    title="MiWa AI Core Service",
    description="Moteur de planification d'itinéraires touristiques pour le Bénin",
    version="3.0.0"
)

# Configuration CORS sécurisée
allowed_origins_raw = os.getenv(
    "ALLOWED_ORIGINS", 
    "http://localhost:3000,http://localhost:3002,http://localhost:8000,http://localhost:8003,http://127.0.0.1:8000,http://127.0.0.1:8003"
)
allowed_origins = [origin.strip() for origin in allowed_origins_raw.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialisation du planificateur unifié
planner = MiWaUnifiedPlanner()

# Modèles de requêtes et de réponses pour la documentation
class PlanRequest(BaseModel):
    budget: float
    duration: int
    preferences: List[str]
    travelers: int = 1
    premium: bool = False
    intensity: str = "balanced"
    mobility: str = "fixed"
    surprise_me: bool = False
    start_date: Optional[str] = None
    destination: Optional[str] = "Cotonou"
    accommodation: Optional[str] = "hotel"
    homeLocation: Optional[str] = ""


@app.post("/api/plan")
@app.post("/plan")
async def generate_itinerary(request: PlanRequest):
    """
    Génère un itinéraire touristique optimisé et personnalisé pour le Bénin.
    """
    logger.info(
        f"📥 Requête de planification reçue : budget={request.budget}€, "
        f"durée={request.duration}j, préférences={request.preferences}, "
        f"intensité={request.intensity}, mobilité={request.mobility}"
    )
    
    try:
        plan = planner.generate_plan(
            budget=request.budget,
            duration=request.duration,
            preferences=request.preferences,
            travelers=request.travelers,
            premium=request.premium,
            intensity=request.intensity,
            mobility=request.mobility,
            surprise_me=request.surprise_me,
            start_date_str=request.start_date
        )
        return plan
    except Exception as e:
        logger.error(f"❌ Erreur lors de la génération de l'itinéraire : {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "error": str(e),
                "message": "Erreur interne lors de la planification"
            }
        )


@app.get("/api/places")
@app.get("/places")
async def get_places():
    """
    Récupère tous les lieux disponibles dans la base de données.
    """
    try:
        places = planner.load_places()
        cities = list(set(p.get('city') for p in places if p.get('city')))
        return {
            "success": True,
            "places": places,
            "total": len(places),
            "cities": cities,
            "total_cities": len(cities)
        }
    except Exception as e:
        logger.error(f"❌ Erreur lors de la récupération des lieux : {e}")
        raise HTTPException(
            status_code=500,
            detail={"success": False, "error": str(e)}
        )


@app.get("/api/health")
@app.get("/health")
async def health_check():
    """
    Vérifie la santé du serveur et de sa connexion à la base de données.
    """
    db_ok = test_connection()
    status = "operational" if db_ok else "degraded"
    return {
        "status": status,
        "message": "Serveur opérationnel" if db_ok else "Base de données inaccessible",
        "database_connected": db_ok,
        "version": "3.0.0"
    }


@app.get("/")
async def root():
    """
    Message de bienvenue de l'API.
    """
    return {
        "message": "MiWa AI Core Engine API - Version 3.0.0 (Unified & Optimized)",
        "status": "operational"
    }


if __name__ == "__main__":
    import uvicorn
    # Lecture du port configuré, par défaut 8005 (port de production interne pour Laravel)
    port = int(os.getenv("AI_PORT", 8005))
    logger.info(f"🚀 Démarrage du serveur IA sur le port {port}...")
    uvicorn.run("server:app", host="127.0.0.1", port=port, reload=True)
