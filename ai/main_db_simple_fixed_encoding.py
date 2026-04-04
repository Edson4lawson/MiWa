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
                    if isinstance(place.get('metadata'), str):
                        try:
                            place['metadata'] = json.loads(place['metadata'])
                        except:
                            place['metadata'] = {}
                    
                    # S'assurer que les coordonnées sont valides
                    if not place.get('coordinates'):
                        place['coordinates'] = {
                            'lat': float(place.get('gps_lat', 0)),
                            'lng': float(place.get('gps_lng', 0))
                        }
                
                print(f"✅ Chargé {len(self.places)} lieux depuis la base de données")
                
        except Exception as e:
            print(f"❌ Erreur de connexion à la base de données: {e}")
            self.places = []
    
    def get_places_by_preferences(self, preferences: List[str], limit: int = 50):
        """Récupérer les lieux selon les préférences avec plus de diversité"""
        if not preferences:
            return random.sample(self.places, min(len(self.places), limit))
        
        # Élargir la recherche pour plus de diversité
        preference_map = {
            'culture': ['historical_site', 'museum', 'monument', 'cultural_center'],
            'beach': ['beach', 'lake', 'waterfront'],
            'adventure': ['nature_reserve', 'park', 'adventure'],
            'food': ['restaurant', 'market', 'food'],
            'nightlife': ['bar', 'nightclub'],
            'luxury': ['luxury_hotel', 'spa', 'premium'],
            'relax': ['spa', 'park', 'beach'],
            'crafts': ['market', 'craft_center', 'art_gallery'],
            'music': ['cultural_center', 'venue', 'festival_ground'],
            'photography': ['scenic_view', 'landmark', 'monument'],
            'religion': ['religious_site', 'temple', 'mosque', 'church']
        }
        
        filtered_places = []
        for pref in preferences:
            related_types = preference_map.get(pref, [pref])
            for place in self.places:
                if place['type'] in related_types:
                    filtered_places.append(place)
        
        # Ajouter des lieux aléatoires pour plus de diversité
        if len(filtered_places) < limit:
            additional_places = [p for p in self.places if p not in filtered_places]
            filtered_places.extend(random.sample(additional_places, min(len(additional_places), limit - len(filtered_places))))
        
        # Éliminer les doublons par ID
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
    
    def generate_plan(self, budget: float, duration: int, preferences: List[str], travelers: int = 1, premium: bool = False, intensity: str = "balanced", mobility: str = "fixed", surprise_me: bool = False):
        """Générer un itinéraire basé sur les vrais lieux de la base de données"""
        
        # Récupérer plus de lieux pour éviter les répétitions
        available_places = self.get_places_by_preferences(preferences, limit=100)
        
        if not available_places:
            # Fallback: utiliser tous les lieux
            available_places = random.sample(self.places, min(len(self.places), 50))
        
        days = []
        used_place_ids = set()
        current_pos = {"lat": 6.5, "lng": 2.5}  # Centre du Bénin
        
        # Slots par jour selon l'intensité
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        
        # Calculer le nombre total d'activités nécessaires
        total_activities_needed = duration * slots_per_day
        
        # Vérifier si on a assez de lieux uniques
        max_unique_places = len(available_places)
        allow_reuse = max_unique_places < total_activities_needed
        
        print(f"📍 Lieux disponibles: {max_unique_places}")
        print(f"🎯 Activités nécessaires: {total_activities_needed}")
        print(f"🔄 Réutilisation autorisée: {allow_reuse}")
        
        for day_num in range(1, duration + 1):
            activities = []
            
            for slot in range(slots_per_day):
                # Trouver le meilleur lieu
                best_place = None
                best_score = -1
                
                for place in available_places:
                    # RÈGLE STRICTE: Pas de répétition si on a assez de lieux
                    if not allow_reuse and place['id'] in used_place_ids:
                        continue
                    
                    # Si réutilisation autorisée, limiter strictement
                    if allow_reuse:
                        usage_count = list(used_place_ids).count(place['id'])
                        if usage_count >= 1:  # Maximum 1 fois par lieu (pas 2!)
                            continue
                    
                    # Calculer le score avec plus de diversité
                    distance = self.estimate_distance(current_pos, place['coordinates'])
                    distance_penalty = max(0, distance - 50) * 2
                    
                    popularity = float(place.get('popularity_score', 4.0))
                    proximity_score = max(0, 100 - distance * 2)
                    
                    # Bonus pour les lieux jamais utilisés
                    usage_count = list(used_place_ids).count(place['id'])
                    diversity_bonus = (2 - usage_count) * 20  # Bonus plus élevé pour la diversité
                    
                    # Facteur aléatoire plus important pour éviter les répétitions
                    random_factor = random.uniform(0, 30) if not surprise_me else random.uniform(0, 60)
                    
                    # Pénalité pour les lieux déjà utilisés dans la même ville
                    city_penalty = 0
                    if activities and any(a['location'] == place['city'] for a in activities):
                        city_penalty = 15
                    
                    final_score = (proximity_score * 0.3) + (popularity * 10 * 0.3) - distance_penalty + diversity_bonus + random_factor - city_penalty
                    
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
                        "price": best_place.get('price_level', 1) * 20,
                        "rating": float(best_place.get('popularity_score', 4.0)),
                        "isPremium": premium and best_place.get('price_level', 1) >= 3,
                        "place_id": best_place['id']
                    }
                    
                    activities.append(activity)
                    used_place_ids.add(best_place['id'])
                    current_pos = best_place['coordinates']
                else:
                    print(f"⚠️  Impossible de trouver un lieu pour le Jour {day_num}, Slot {slot}")
            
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
        
        # Vérification finale des répétitions
        all_place_ids = []
        for day in days:
            for activity in day["activities"]:
                all_place_ids.append(activity.get("place_id"))
        
        unique_place_ids = set(all_place_ids)
        actual_repetitions = len(all_place_ids) - len(unique_place_ids)
        
        result = {
            "summary": {
                "total_budget": budget,
                "estimated_cost": total_cost,
                "duration": duration,
                "travelers": travelers,
                "premium": premium,
                "intensity": intensity,
                "mobility": mobility,
                "base_zone": random.choice([p['city'] for p in self.places[:5]]),
                "total_activities": sum(len(day["activities"]) for day in days),
                "estimated_time": sum(day["estimated_time"] for day in days),
                "places_used": len(unique_place_ids),
                "places_reused": actual_repetitions,
                "reuse_enabled": allow_reuse,
                "available_places": len(available_places)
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
        
        print(f"✅ Itinéraire généré: {len(unique_place_ids)} lieux uniques, {actual_repetitions} répétitions")
        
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
    surprise_me: bool = Body(False)
):
    """Endpoint pour générer un itinéraire"""
    try:
        result = planner.generate_plan(
            budget=budget,
            duration=duration,
            preferences=preferences,
            travelers=travelers,
            premium=premium,
            intensity=intensity,
            mobility=mobility,
            surprise_me=surprise_me
        )
        return result
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Erreur lors de la génération de l'itinéraire"
        }

@app.get("/api/places")
async def get_places():
    """Endpoint pour récupérer tous les lieux disponibles"""
    try:
        return {
            "success": True,
            "places": planner.places,
            "total": len(planner.places),
            "cities": list(set(place['city'] for place in planner.places)),
            "total_cities": len(set(place['city'] for place in planner.places))
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.get("/")
async def root():
    """Endpoint de test"""
    return {
        "message": "MiWa AI Planner API - Fixed Version (Encoding)",
        "version": "2.0",
        "places_loaded": len(planner.places),
        "cities_loaded": len(set(place['city'] for place in planner.places)),
        "features": ["geographic_diversity", "no_repetitions", "city_balancing", "fixed_encoding"],
        "status": "operational"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
