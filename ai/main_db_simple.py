# -*- coding: utf-8 -*-
from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
import os
import sys
import pymysql
import json
import random
from typing import List, Dict
from dotenv import load_dotenv

# Forcer l'encodage UTF-8 pour Windows
if sys.platform == 'win32':
    import locale
    try:
        locale.setlocale(locale.LC_ALL, 'fr_FR.UTF-8')
    except:
        try:
            locale.setlocale(locale.LC_ALL, 'French_France.1252')
        except:
            pass

# Charger les variables d'environnement
load_dotenv()

app = FastAPI()

# Enable CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration from .env
db_config = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "MIWa"),
    "port": int(os.getenv("DB_PORT", 3306))
}

class MiWaDBPlanner:
    def __init__(self):
        self.places = []
        self.load_places_from_db()
    
    def load_places_from_db(self):
        """Charger tous les lieux depuis la base de données MySQL"""
        try:
            conn = pymysql.connect(**db_config)
            with conn.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute("""
                    SELECT * FROM places 
                    WHERE is_verified = 1 
                    AND deleted_at IS NULL
                    ORDER BY popularity_score DESC
                """)
                self.places = cursor.fetchall()
                
                # Parser les metadata JSON
                for place in self.places:
                    if isinstance(place['metadata'], str):
                        try:
                            place['metadata'] = json.loads(place['metadata'])
                        except:
                            place['metadata'] = {}
                    else:
                        place['metadata'] = place['metadata'] or {}
                    
                    # Ajouter les coordonnées
                    place['coordinates'] = {
                        'lat': float(place['gps_lat']),
                        'lng': float(place['gps_lng'])
                    }
                
                print(f"✅ Chargé {len(self.places)} lieux depuis la base de données")
                
        except Exception as e:
            print(f"❌ Erreur de connexion DB: {e}")
            self.places = []
    
    def get_places_by_preferences(self, preferences: List[str], limit: int = 20):
        """Récupérer les lieux selon les préférences"""
        if not self.places:
            return []
        
        # Mapping des préférences vers catégories
        preference_mapping = {
            'culture': ['culture', 'history', 'museum', 'historical_site'],
            'nature': ['park', 'beach', 'nature'],
            'beach': ['beach'],
            'food': ['restaurant'],
            'nightlife': ['bar', 'club'],
            'adventure': ['adventure', 'park'],
            'detente': ['beach', 'park'],
            'luxury': ['hotel', 'restaurant']
        }
        
        filtered_places = []
        for pref in preferences:
            mapped_categories = preference_mapping.get(pref.lower(), [pref.lower()])
            
            for place in self.places:
                place_categories = place['metadata'].get('categories', [])
                if any(cat in mapped_categories for cat in place_categories):
                    filtered_places.append(place)
        
        # Éviter les doublons
        unique_places = []
        seen_ids = set()
        for place in filtered_places:
            if place['id'] not in seen_ids:
                unique_places.append(place)
                seen_ids.add(place['id'])
        
        return unique_places[:limit]
    
    def estimate_distance(self, pos1, pos2):
        """Estimer la distance entre deux points GPS"""
        lat1, lng1 = pos1['lat'], pos1['lng']
        lat2, lng2 = pos2['lat'], pos2['lng']
        
        # Formule Haversine simplifiée
        return ((lat2 - lat1) ** 2 + (lng2 - lng1) ** 2) ** 0.5 * 111
    
    def generate_plan(self, budget: float, duration: int, preferences: List[str], travelers: int = 1, premium: bool = False, intensity: str = "balanced", mobility: str = "fixed", surprise_me: bool = False, destination: str = "Cotonou", accommodation: str = "hotel", homeLocation: str = ""):
        """Générer un itinéraire basé sur les vrais lieux de la base de données"""
        
        # Récupérer les lieux selon les préférences
        available_places = self.get_places_by_preferences(preferences)
        
        if not available_places:
            # Fallback: utiliser tous les lieux
            available_places = random.sample(self.places, min(len(self.places), 20))
        
        days = []
        used_place_ids = set()
        
        # Obtenir la position de départ basée sur la destination ou le domicile
        base_zone_name = destination
        
        # Dictionnaire basique de coordonnées des villes du Bénin
        city_coords = {
            "cotonou": {"lat": 6.36536, "lng": 2.41833},
            "fidjrossè": {"lat": 6.35336, "lng": 2.37833},
            "calavi": {"lat": 6.44465, "lng": 2.35532},
            "abomey-calavi": {"lat": 6.44465, "lng": 2.35532},
            "ouidah": {"lat": 6.36882, "lng": 2.08332},
            "porto-novo": {"lat": 6.4975, "lng": 2.62361},
            "abomey": {"lat": 7.18286, "lng": 1.99119},
            "parakou": {"lat": 9.33716, "lng": 2.63031},
            "bohaicon": {"lat": 7.17066, "lng": 2.06208},
            "natitingou": {"lat": 10.30416, "lng": 1.37962},
        }
        
        # Déterminer la position centrale
        current_pos = {"lat": 6.5, "lng": 2.5}  # Défaut : Centre du Sud-Bénin
        
        # Essayer de trouver la localisation à partir du domicile si spécifié
        if accommodation == "domicile" and homeLocation:
            for city, coords in city_coords.items():
                if city.lower() in homeLocation.lower():
                    current_pos = coords
                    base_zone_name = homeLocation
                    break
        else:
            # Sinon, utiliser la destination sélectionnée
            for city, coords in city_coords.items():
                if city.lower() in destination.lower():
                    current_pos = coords
                    break
        
        # Slots par jour selon l'intensité
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        
        total_activities_needed = duration * slots_per_day
        
        # Mapping budget vers price_level cible
        budget_target = {"low": 1, "medium": 2, "high": 3.5}.get(budget, 2)
        
        # Forcer la non-répétition des lieux
        allow_reuse = False
        
        for day_num in range(1, duration + 1):
            activities = []
            
            for slot in range(slots_per_day):
                # Trouver le meilleur lieu
                best_place = None
                best_score = -1
                
                for place in available_places:
                    # Skip les lieux déjà utilisés seulement si on a assez de lieux
                    if not allow_reuse and place['id'] in used_place_ids:
                        continue
                    
                    # Si réutilisation autorisée, limiter le nombre d'utilisations par lieu
                    if allow_reuse and list(used_place_ids).count(place['id']) >= 2:
                        continue  # Maximum 2 fois par lieu
                    
                    # Calculer le score
                    distance = self.estimate_distance(current_pos, place['coordinates'])
                    distance_penalty = max(0, distance - 50) * 2  # Pénalité pour grandes distances
                    
                    popularity = float(place.get('popularity_score', 4.0))
                    proximity_score = max(0, 100 - distance * 2)
                    
                    # Bonus pour les lieux moins utilisés
                    usage_count = list(used_place_ids).count(place['id'])
                    diversity_bonus = (3 - usage_count) * 10
                    
                    # NOUVEAU: Facteur de budget (plus proche du budget cible est meilleur)
                    price_val = float(place.get('price_level', 1))
                    price_match = max(0, 30 - abs(price_val - budget_target) * 15)
                    
                    # NOUVEAU: Facteur aléatoire pour éviter la répétition
                    random_factor = random.uniform(0, 15) if not surprise_me else random.uniform(0, 50)
                    
                    final_score = (proximity_score * 0.4) + (popularity * 10 * 0.4) - distance_penalty + diversity_bonus + price_match + random_factor
                    
                    if final_score > best_score:
                        best_score = final_score
                        best_place = place
                
                if best_place:
                    # Créer l'activité
                    activity = {
                        "id": f"activity_{day_num}_{slot}",
                        "title": best_place['name'],
                        "description": best_place['description'] or f"Découvrez {best_place['name']} au Bénin",
                        "location": best_place['city'],
                        "coordinates": best_place['coordinates'],
                        "time": f"{9 + slot * 3}:00",
                        "duration": best_place['metadata'].get('avg_duration', 90),
                        "type": best_place['type'],
                        "price": best_place.get('price_level', 1) * 20,  # Estimation de prix
                        "rating": float(best_place.get('popularity_score', 4.0)),
                        "isPremium": premium and best_place.get('price_level', 1) >= 3,
                        "is_reused": allow_reuse and best_place['id'] in used_place_ids  # Indiquer si réutilisé
                    }
                    
                    activities.append(activity)
                    used_place_ids.add(best_place['id'])
                    current_pos = best_place['coordinates']
            
            # Créer le jour
            day_data = {
                "day": day_num,
                "title": f"Jour {day_num}",
                "date": f"2024-03-{day_num:02d}",
                "activities": activities,
                "total_cost": sum(a["price"] for a in activities),
                "estimated_time": sum(a["duration"] for a in activities)
            }
            days.append(day_data)
        
        # Calculer les totaux
        total_cost = sum(day["total_cost"] for day in days)
        
        result = {
            "summary": {
                "total_budget": budget,
                "estimated_cost": total_cost,
                "duration": duration,
                "travelers": travelers,
                "premium": premium,
                "intensity": intensity,
                "mobility": mobility,
                "base_zone": base_zone_name,
                "total_activities": sum(len(day["activities"]) for day in days),
                "estimated_time": sum(day["estimated_time"] for day in days),
                "places_used": len(used_place_ids),
                "places_reused": len(used_place_ids) - len(set(used_place_ids)) if allow_reuse else 0,
                "reuse_enabled": allow_reuse
            },
            "days": days,
            "budget_breakdown": {
                "activities": total_cost * 0.4,
                "accommodation": total_cost * 0.3,
                "transport": total_cost * 0.1,
                "food": total_cost * 0.15,
                "safety_margin": total_cost * 0.05
            },
            "success": True
        }
        result["summary"]["estimated_real_cost"] = total_cost
        
        return result

# Initialiser le planner
planner = MiWaDBPlanner()

@app.post("/api/plan")
async def get_plan(
    budget: float = Body(...),
    duration: int = Body(...),
    preferences: List[str] = Body(...),
    travelers: int = Body(1),
    premium: bool = Body(False),
    intensity: str = Body("balanced"),
    mobility: str = Body("fixed"),
    surprise_me: bool = Body(False),
    destination: str = Body("Cotonou"),
    accommodation: str = Body("hotel"),
    homeLocation: str = Body("")
):
    try:
        result = planner.generate_plan(
            budget=budget,
            duration=duration,
            preferences=preferences,
            travelers=travelers,
            premium=premium,
            intensity=intensity,
            mobility=mobility,
            surprise_me=surprise_me,
            destination=destination,
            accommodation=accommodation,
            homeLocation=homeLocation
        )
        
        return result
        
    except Exception as e:
        return {
            "error": f"Erreur lors de la génération du plan: {str(e)}",
            "success": False
        }

@app.get("/")
async def root():
    return {"message": "MiWa AI Planner API - Database Version", "status": "running", "places_loaded": len(planner.places)}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "planner": "database", "places_count": len(planner.places)}

@app.get("/places")
async def get_places():
    return {"places": len(planner.places), "sample": planner.places[:3]}

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8005))
    uvicorn.run(app, host=host, port=port)
