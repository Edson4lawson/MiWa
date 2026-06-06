"""
MiWa — Module de Scoring des Lieux
Calcule le score d'intérêt d'un lieu pour un profil et un contexte donnés
"""
import random
from typing import Dict, List, Set, Optional
from utils.geo import haversine
from utils.seasonality import get_season_factor


# Mappage des préférences vers les types de lieux réels en base de données
PREFERENCE_MAP = {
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


class MiWaScorer:
    @staticmethod
    def calculate_score(
        place: Dict,
        current_pos: Dict,
        preferences: List[str],
        used_cities: Set[str],
        day_cities: Set[str],
        recent_types: List[str],
        profile: str,
        surprise_me: bool = False,
        min_cities_per_day: int = 1,
        month: Optional[int] = None
    ) -> float:
        """
        Calcule le score final d'un lieu pour le slot actuel.
        Pondère la proximité, la popularité, le profil utilisateur, la saisonnalité et la diversité.
        """
        # 1. Extraction des coordonnées du lieu
        place_coords = place.get('coordinates') or {
            'lat': float(place.get('gps_lat', 0)),
            'lng': float(place.get('gps_lng', 0))
        }

        # 2. Calcul de la distance et pénalité
        dist = haversine(current_pos, place_coords)
        
        # Pénalité de distance progressive
        # Pour éviter des trajets trop longs inutiles
        if dist > 60:
            dist_penalty = (dist - 40) * 8
        elif dist > 40:
            dist_penalty = (dist - 40) * 4
        else:
            dist_penalty = 0

        # Score de proximité de base (0 à 100)
        proximity_score = max(0.0, 100.0 - dist * 2.5)

        # 3. Score d'adéquation aux préférences (0 à 100)
        pref_score = 0.0
        p_prefs = [p.lower() for p in preferences]
        
        # Vérification par type de lieu
        place_type = place.get('type', '').lower()
        
        # Vérification dans le preference map
        matching_prefs = 0
        for pref in p_prefs:
            related_types = PREFERENCE_MAP.get(pref, [pref])
            if place_type in [t.lower() for t in related_types]:
                matching_prefs += 1
                
        # Vérification dans les catégories du metadata (si existantes)
        metadata = place.get('metadata') or {}
        p_cats = [c.lower() for c in metadata.get('categories', [])]
        cat_matches = len(set(p_cats) & set(p_prefs))
        
        total_matches = matching_prefs + cat_matches
        if total_matches > 0:
            pref_score = min(100.0, total_matches * 40.0)
            
        # Mode Surprise Me : si surprise, valorise les activités non préférées aléatoirement
        if surprise_me and total_matches == 0:
            pref_score = random.uniform(30.0, 80.0)

        # 4. Score de popularité
        popularity = float(place.get('popularity_score', 4.0))

        # 5. Bonus de diversité géographique
        city = place.get('city', '')
        city_bonus = 0.0
        if city not in used_cities:
            city_bonus = 35.0  # Encourage l'exploration de nouvelles villes
        elif city not in day_cities:
            city_bonus = 15.0  # Encourage le changement de ville pour ce jour
        elif len(day_cities) >= min_cities_per_day:
            # Pénalité si on a déjà trop de lieux dans la même ville ce jour-là
            city_bonus = -10.0

        # 6. Bonus de diversité des types
        type_bonus = 0.0
        if place_type not in recent_types:
            type_bonus = 20.0

        # 7. Facteur de saisonnalité (météo et praticabilité)
        season_factor = get_season_factor(place, month)

        # 8. Facteur d'adaptation au profil utilisateur
        profile_factor = 1.0
        price_level = int(place.get('price_level', 1))
        
        if profile == "Luxe":
            # Le profil luxe préfère les lieux de niveau supérieur et les hôtels premium
            if price_level >= 3:
                profile_factor = 1.2
            elif price_level == 1:
                profile_factor = 0.8
        elif profile == "Backpacker":
            # Le profil backpacker pénalise les lieux trop chers
            if price_level >= 3:
                profile_factor = 0.5
            elif price_level == 1:
                profile_factor = 1.2

        # 9. Facteur aléatoire pour la variété
        random_factor = random.uniform(0.0, 20.0)
        if surprise_me:
            random_factor += random.uniform(0.0, 25.0)

        # 10. Assemblage du score final
        # Proximité (30%) + Préférence (40%) + Popularité (30%)
        base_score = (proximity_score * 0.3) + (pref_score * 0.4) + (popularity * 10.0 * 0.3)
        
        # Application des multiplicateurs et des bonus
        final_score = (base_score * season_factor * profile_factor) + city_bonus + type_bonus + random_factor - dist_penalty

        return round(final_score, 2)
