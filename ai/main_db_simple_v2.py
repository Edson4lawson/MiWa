from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
import os
import pymysql
import json
import random
from typing import List, Dict
from dotenv import load_dotenv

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

class MiWaDBPlannerV2:
    def __init__(self):
        self.places = []
        self.places_by_city = {}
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
                
                # Grouper par ville pour la diversité
                self.places_by_city = {}
                for place in self.places:
                    city = place['city']
                    if city not in self.places_by_city:
                        self.places_by_city[city] = []
                    self.places_by_city[city].append(place)
                
                print(f"✅ Chargé {len(self.places)} lieux depuis {len(self.places_by_city)} villes")
                
        except Exception as e:
            print(f"❌ Erreur de connexion à la base de données: {e}")
            self.places = []
            self.places_by_city = {}
    
    def get_diverse_places(self, preferences: List[str], limit: int = 100):
        """Récupérer des lieux avec diversité géographique garantie"""
        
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
        
        # Récupérer les lieux par préférences
        preferred_places = []
        for pref in preferences:
            related_types = preference_map.get(pref, [pref])
            for place in self.places:
                if place['type'] in related_types:
                    preferred_places.append(place)
        
        # Ajouter des lieux aléatoires pour plus de diversité
        if len(preferred_places) < limit:
            additional_places = [p for p in self.places if p not in preferred_places]
            preferred_places.extend(random.sample(additional_places, min(len(additional_places), limit - len(preferred_places))))
        
        # Éliminer les doublons par ID
        unique_places = []
        seen_ids = set()
        for place in preferred_places:
            if place['id'] not in seen_ids:
                unique_places.append(place)
                seen_ids.add(place['id'])
        
        # Assurer la diversité géographique
        diverse_places = self.ensure_geographic_diversity(unique_places[:limit])
        
        return diverse_places
    
    def ensure_geographic_diversity(self, places: List[Dict], min_cities: int = 5):
        """Assurer une diversité géographique minimale"""
        
        if len(self.places_by_city) <= min_cities:
            return places  # Pas assez de villes disponibles
        
        # Grouper par ville
        city_groups = {}
        for place in places:
            city = place['city']
            if city not in city_groups:
                city_groups[city] = []
            city_groups[city].append(place)
        
        # Si on a déjà assez de villes, retourner les places
        if len(city_groups) >= min_cities:
            return places
        
        # Sinon, ajouter des lieux d'autres villes
        result_places = places.copy()
        available_cities = set(self.places_by_city.keys()) - set(city_groups.keys())
        
        # Ajouter des lieux aléatoires d'autres villes
        for city in list(available_cities)[:min_cities - len(city_groups)]:
            city_places = self.places_by_city[city]
            if city_places:
                result_places.append(random.choice(city_places))
        
        return result_places
    
    def estimate_distance(self, pos1, pos2):
        """Estimer la distance entre deux points GPS"""
        lat1, lng1 = pos1['lat'], pos1['lng']
        lat2, lng2 = pos2['lat'], pos2['lng']
        
        # Formule Haversine simplifiée
        return ((lat2 - lat1) ** 2 + (lng2 - lng1) ** 2) ** 0.5 * 111
    
    def generate_plan(self, budget: float, duration: int, preferences: List[str], travelers: int = 1, premium: bool = False, intensity: str = "balanced", mobility: str = "fixed", surprise_me: bool = False):
        """Générer un itinéraire avec diversité géographique garantie"""
        
        # Récupérer des lieux diversifiés
        available_places = self.get_diverse_places(preferences, limit=100)
        
        if not available_places:
            # Fallback: utiliser tous les lieux
            available_places = random.sample(self.places, min(len(self.places), 50))
        
        days = []
        used_place_ids = set()
        used_cities = set()
        current_pos = {"lat": 6.5, "lng": 2.5}  # Centre du Bénin
        
        # Slots par jour selon l'intensité
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        
        # Calculer le nombre total d'activités nécessaires
        total_activities_needed = duration * slots_per_day
        
        # Stratégie de diversité: forcer au minimum X villes différentes
        min_cities_per_day = max(1, min(3, len(self.places_by_city) // duration))
        
        print(f"📍 Lieux disponibles: {len(available_places)}")
        print(f"🏙️  Villes disponibles: {len(self.places_by_city)}")
        print(f"🎯 Activités nécessaires: {total_activities_needed}")
        print(f"🌍 Villes minimum par jour: {min_cities_per_day}")
        
        for day_num in range(1, duration + 1):
            activities = []
            day_cities = set()
            
            for slot in range(slots_per_day):
                # Trouver le meilleur lieu avec diversité garantie
                best_place = None
                best_score = -1
                
                for place in available_places:
                    # RÈGLE STRICTE: Pas de répétition par ID
                    if place['id'] in used_place_ids:
                        continue
                    
                    # RÈGLE DE DIVERSITÉ: Limiter les lieux par ville par jour
                    if place['city'] in day_cities and len(day_cities) >= min_cities_per_day:
                        continue
                    
                    # Calculer le score avec bonus de diversité
                    distance = self.estimate_distance(current_pos, place['coordinates'])
                    distance_penalty = max(0, distance - 50) * 2
                    
                    popularity = float(place.get('popularity_score', 4.0))
                    proximity_score = max(0, 100 - distance * 2)
                    
                    # Bonus pour les nouvelles villes
                    city_bonus = 0
                    if place['city'] not in used_cities:
                        city_bonus = 30  # Bonus élevé pour nouvelle ville
                    elif place['city'] not in day_cities:
                        city_bonus = 15  # Bonus moyen pour nouvelle ville du jour
                    
                    # Bonus pour les types non utilisés récemment
                    recent_types = [a.get('type') for a in activities]
                    type_bonus = 20 if place['type'] not in recent_types else 0
                    
                    # Facteur aléatoire
                    random_factor = random.uniform(0, 25) if not surprise_me else random.uniform(0, 50)
                    
                    final_score = (proximity_score * 0.25) + (popularity * 10 * 0.25) - distance_penalty + city_bonus + type_bonus + random_factor
                    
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
                    used_cities.add(best_place['city'])
                    day_cities.add(best_place['city'])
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
                "estimated_time": sum(a["duration"] for a in activities),
                "cities_visited": list(day_cities)
            }
            days.append(day_data)
        
        # Calculer les totaux
        total_cost = sum(day["total_cost"] for day in days)
        
        # Statistiques de diversité
        all_cities = []
        for day in days:
            all_cities.extend(day["cities_visited"])
        unique_cities = list(set(all_cities))
        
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
                "places_used": len(used_place_ids),
                "places_reused": 0,  # Plus de répétitions!
                "cities_visited": len(unique_cities),
                "cities_list": unique_cities,
                "geographic_diversity": len(unique_cities) / duration,
                "reuse_enabled": False,
                "available_places": len(available_places),
                "available_cities": len(self.places_by_city)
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
        
        print(f"✅ Itinéraire généré: {len(used_place_ids)} lieux uniques, {len(unique_cities)} villes")
        print(f"🌍 Diversité géographique: {len(unique_cities)}/{duration} villes ({len(unique_cities)/duration*100:.1f}%)")
        
        return result

# Initialiser le planner
planner = MiWaDBPlannerV2()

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
            "cities": list(planner.places_by_city.keys()),
            "total_cities": len(planner.places_by_city)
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
        "message": "MiWa AI Planner API - Version 2.0 (Diversity Enhanced)",
        "version": "2.0",
        "places_loaded": len(planner.places),
        "cities_loaded": len(planner.places_by_city),
        "features": ["geographic_diversity", "no_repetitions", "city_balancing"],
        "status": "operational"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
