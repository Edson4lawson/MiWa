"""
MiWa — Planificateur Unifié
Coordonne le chargement des lieux, l'allocation budgétaire, le scoring et l'optimisation
"""
import os
import json
import random
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Set, Optional

from db.connection import execute_query
from utils.geo import haversine, estimate_travel_time, BENIN_CITIES_COORDS
from utils.seasonality import get_season_factor, get_season_recommendations
from utils.feasibility import is_day_feasible, build_schedule, filter_feasible_activities, DAY_START_MINUTES, DAY_END_MINUTES
from utils.optimizer import optimize_day_activities
from core.scorer import MiWaScorer

logger = logging.getLogger("miwa.planner")


class MiWaUnifiedPlanner:
    def __init__(self):
        self.zones = ["Cotonou", "Ouidah", "Grand-Popo", "Abomey", "Natitingou", "Porto-Novo", "Parakou"]
        self.categories = ["adventure", "beach", "culture", "nature", "history", "business", "luxury", "religion"]
        
    def load_places(self) -> List[Dict]:
        """Charge tous les lieux validés depuis la base de données via connection pooling."""
        try:
            sql = """
                SELECT * FROM places 
                WHERE is_verified = 1 
                AND deleted_at IS NULL
                ORDER BY popularity_score DESC
            """
            rows = execute_query(sql)
            places = []
            
            for row in rows:
                place = dict(row)
                
                # Parsing des métadonnées
                metadata = {}
                if place.get('metadata'):
                    if isinstance(place['metadata'], str):
                        try:
                            metadata = json.loads(place['metadata'])
                        except Exception as e:
                            logger.warning(f"Erreur de décodage metadata pour le lieu {place.get('id')}: {e}")
                    elif isinstance(place['metadata'], dict):
                        metadata = place['metadata']
                place['metadata'] = metadata
                
                # Normalisation des coordonnées
                place['coordinates'] = {
                    'lat': float(place.get('gps_lat', 0.0) or 0.0),
                    'lng': float(place.get('gps_lng', 0.0) or 0.0)
                }
                
                # Normalisation des catégories
                place['categories'] = metadata.get('categories', [place.get('type')])
                place['avg_duration'] = metadata.get('avg_duration', 90)
                
                places.append(place)
                
            logger.info(f"✅ Chargé {len(places)} lieux depuis la base de données")
            return places
            
        except Exception as e:
            logger.error(f"❌ Erreur lors du chargement des lieux: {e}")
            return []

    def generate_plan(
        self,
        budget: float,
        duration: int,
        preferences: List[str],
        travelers: int = 1,
        premium: bool = False,
        intensity: str = "balanced",
        mobility: str = "fixed",
        surprise_me: bool = False,
        start_date_str: Optional[str] = None
    ) -> Dict:
        """
        Génère un itinéraire complet optimisé de A à Z.
        """
        budget = float(budget)
        duration = int(duration)
        travelers = int(travelers)

        # Filtrer et valider les préférences pour éviter les valeurs inconnues
        from core.scorer import PREFERENCE_MAP
        valid_preferences = [p for p in preferences if p.lower() in PREFERENCE_MAP]
        if not valid_preferences:
            logger.warning(f"⚠️ Préférences reçues invalides ou inconnues : {preferences}. Utilisation de préférences génériques.")
            valid_preferences = ["culture", "relax", "adventure"]
        preferences = valid_preferences
        
        # 1. Détermination du profil
        profile = self._determine_profile(preferences, premium, budget / duration)
        
        # 2. Allocation Budgétaire Dynamique
        budget_alloc = self._allocate_budget_dynamic(budget, duration, travelers, profile)
        
        # 3. Chargement des données
        all_places = self.load_places()
        if not all_places:
            raise ValueError("Impossible de charger les lieux depuis la base de données.")
            
        # 4. Dates de voyage dynamiques
        if start_date_str:
            try:
                start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            except ValueError:
                logger.warning(f"Format de date invalide '{start_date_str}', utilisation de la date par défaut")
                start_date = datetime.now() + timedelta(days=3)
        else:
            start_date = datetime.now() + timedelta(days=3)
            
        month = start_date.month

        # 5. Choix de la zone de base (Point d'ancrage)
        base_zone = self._select_base_zone(preferences, budget_alloc, all_places)
        
        # 6. Sélection de l'hébergement initial
        initial_accommodation = self._select_accommodation(base_zone, budget_alloc['accommodation'] / duration, profile, all_places)
        
        # 7. Planification jour par jour
        days = []
        used_place_ids = set()
        used_cities = set()
        
        # Filtrer les hôtels pour n'avoir que les activités
        activities_pool = [p for p in all_places if p.get('type') != 'hotel']
        
        current_accommodation = initial_accommodation
        current_pos = current_accommodation['coordinates']
        
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        min_cities_per_day = max(1, min(3, len(set(p['city'] for p in all_places)) // duration))
        
        # Liste des noms de slots pour l'affichage
        slots_names = ["Matin", "Midi", "Après-midi", "Soir"]

        for day_num in range(1, duration + 1):
            day_date = (start_date + timedelta(days=day_num - 1)).strftime("%Y-%m-%d")
            day_activities = []
            day_cities = set()
            recent_types = []
            
            # Position de départ du jour = hébergement de la veille
            day_start_pos = current_accommodation['coordinates']
            current_pos = day_start_pos
            current_time_minutes = DAY_START_MINUTES
            
            for slot in range(slots_per_day):
                # Trouver la meilleure activité suivante
                best_place = None
                best_score = -999999.0
                best_travel_time = 0
                
                # Évaluer les candidats
                for place in activities_pool:
                    if place['id'] in used_place_ids:
                        continue
                    
                    # Estimer le temps de trajet depuis la position actuelle
                    place_coords = place['coordinates']
                    travel_time = estimate_travel_time(current_pos, place_coords)
                    
                    # Contrainte de faisabilité horaire : vérifier s'il reste assez de temps
                    # duration + trajet + buffer
                    duration_act = place['avg_duration']
                    total_time_needed = travel_time + 15 + duration_act
                    
                    # La marge pour les slots restants de la journée
                    remaining_slots = slots_per_day - slot
                    margin = (remaining_slots - 1) * 45  # 45 min par slot restant
                    
                    if current_time_minutes + total_time_needed + margin > DAY_END_MINUTES:
                        continue # Trop tard pour cette activité aujourd'hui
                        
                    # Calcul du score avec MiWaScorer
                    score = MiWaScorer.calculate_score(
                        place=place,
                        current_pos=current_pos,
                        preferences=preferences,
                        used_cities=used_cities,
                        day_cities=day_cities,
                        recent_types=recent_types,
                        profile=profile,
                        surprise_me=surprise_me,
                        min_cities_per_day=min_cities_per_day,
                        month=month
                    )
                    
                    if score > best_score:
                        best_score = score
                        best_place = place
                        best_travel_time = travel_time
                
                if best_place:
                    # Ajouter l'activité
                    slot_name = slots_names[slot] if slot < len(slots_names) else f"Activité {slot+1}"
                    
                    # Calculer les prix réels en FCFA (1 EUR = 655.957 FCFA) et formater
                    eur_price = best_place.get('price_level', 1) * 20
                    fcfa_price = int(eur_price * 655.957)
                    
                    day_activities.append({
                        "id": f"activity_{day_num}_{slot}",
                        "slot": slot_name,
                        "title": best_place['name'],
                        "location": best_place['city'],
                        "description": best_place.get('description') or f"Découvrez {best_place['name']} à {best_place['city']}",
                        "duration": best_place['avg_duration'],
                        "price": eur_price, # Conserver l'euro pour la compatibilité avec le frontend existant
                        "price_fcfa": fcfa_price,
                        "rating": float(best_place.get('popularity_score', 4.0)),
                        "type": best_place['type'],
                        "coordinates": best_place['coordinates'],
                        "isPremium": premium and best_place.get('price_level', 1) >= 3,
                        "place_id": best_place['id'],
                        "travel_time_from_prev": best_travel_time
                    })
                    
                    used_place_ids.add(best_place['id'])
                    used_cities.add(best_place['city'])
                    day_cities.add(best_place['city'])
                    
                    # Mise à jour des variables de tracking
                    current_pos = best_place['coordinates']
                    current_time_minutes += best_travel_time + 15 + best_place['avg_duration']
                    
                    recent_types.append(best_place['type'])
                    if len(recent_types) > 3:
                        recent_types.pop(0)

            # Logique de réorganisation locale 2-opt (TSP) pour minimiser la distance du jour
            if day_activities and len(day_activities) > 1:
                optimized_acts, dist_before, dist_after = optimize_day_activities(
                    day_activities, day_start_pos, respect_morning_first=True
                )
                day_activities = optimized_acts
                saved_km = round(max(0.0, dist_before - dist_after), 1)
            else:
                saved_km = 0.0

            # Reconstruction des horaires précis post-optimisation
            # Calcul des temps de trajet mis à jour
            travel_times = []
            prev_coords = day_start_pos
            for act in day_activities:
                travel_times.append(estimate_travel_time(prev_coords, act['coordinates']))
                prev_coords = act['coordinates']
                
            scheduled_activities = build_schedule(day_activities, travel_times)

            # Logique Nomade : si nomadic et la ville finale a changé, choisir un hôtel dans cette ville
            if mobility == 'nomadic' and scheduled_activities:
                last_city = scheduled_activities[-1]['location']
                if last_city != current_accommodation.get('city'):
                    new_acc = self._select_accommodation(last_city, budget_alloc['accommodation'] / duration, profile, all_places)
                    if new_acc:
                        current_accommodation = new_acc

            # Coût journalier
            daily_cost = sum(a['price'] for a in scheduled_activities)
            active_duration = sum(a['duration'] for a in scheduled_activities)
            total_travel = sum(travel_times)

            day_data = {
                "day": day_num,
                "title": f"Jour {day_num}",
                "date": day_date,
                "activities": scheduled_activities,
                "accommodation": {
                    "id": current_accommodation['id'],
                    "name": current_accommodation['name'],
                    "city": current_accommodation.get('city'),
                    "coords": current_accommodation['coordinates'],
                    "description": current_accommodation.get('description', '')
                },
                "total_active_time": active_duration + total_travel,
                "daily_cost": daily_cost,
                "estimated_time": active_duration + total_travel,
                "cities_visited": list(day_cities),
                "optimization": {
                    "saved_km": saved_km
                }
            }
            days.append(day_data)

        # 8. Calcul des scores globaux et totaux
        total_activities_cost = sum(d['daily_cost'] for d in days)
        total_cost = total_activities_cost + budget_alloc.get('accommodation', 0) + budget_alloc.get('transport', 0) + budget_alloc.get('food', 0)
        
        scores = self._calculate_advanced_scores(days, budget_alloc, profile)
        
        # 9. Conseils locaux et météo
        security_info = self._get_security_and_local_advice(base_zone)
        weather_info = get_season_recommendations(month)

        return {
            "summary": {
                "base_zone": base_zone,
                "profile": profile,
                "total_budget": budget,
                "estimated_cost": total_cost,
                "estimated_real_cost": round(total_cost, 2),
                "duration": duration,
                "travelers": travelers,
                "premium": premium,
                "intensity": intensity,
                "mobility": mobility,
                "initial_accommodation": initial_accommodation,
                "scores": scores,
                "badges": self._get_quality_badges(profile, scores),
                "marge_securite": "15-20 min de flexibilité incluse par étape",
                "places_used": len(used_place_ids),
                "cities_visited": len(set(c for d in days for c in d['cities_visited'])),
                "start_date": start_date.strftime("%Y-%m-%d")
            },
            "budget_breakdown": budget_alloc,
            "days": days,
            "security": security_info,
            "weather_adaptation": weather_info,
            "success": True
        }

    def _determine_profile(self, prefs: List[str], premium: bool, daily_budget: float) -> str:
        """Détermine le profil type de l'utilisateur."""
        p_lower = [p.lower() for p in prefs]
        if premium or daily_budget > 300:
            return "Luxe"
        if daily_budget < 80:
            return "Backpacker"
        if "aventure" in p_lower or "nature" in p_lower or "adventure" in p_lower:
            return "Explorateur"
        if "culture" in p_lower or "histoire" in p_lower or "history" in p_lower:
            return "Culture"
        if "plage" in p_lower or "detente" in p_lower or "beach" in p_lower or "relax" in p_lower:
            return "Détente"
        return "Explorateur"

    def _allocate_budget_dynamic(self, total: float, duration: int, travelers: int, profile: str) -> Dict:
        """Alloue dynamiquement le budget total aux différents postes de dépense."""
        safety_margin = total * 0.10
        usable = total - safety_margin
        
        ratios = {
            "Luxe": {"accommodation": 0.50, "transport": 0.20, "food": 0.15, "activities": 0.15},
            "Backpacker": {"accommodation": 0.25, "transport": 0.25, "food": 0.30, "activities": 0.20},
            "Explorateur": {"accommodation": 0.35, "transport": 0.25, "food": 0.20, "activities": 0.20},
            "Culture": {"accommodation": 0.40, "transport": 0.20, "food": 0.20, "activities": 0.20},
            "Détente": {"accommodation": 0.45, "transport": 0.15, "food": 0.20, "activities": 0.20}
        }.get(profile, {"accommodation": 0.35, "transport": 0.25, "food": 0.20, "activities": 0.20})
        
        return {
            "accommodation": usable * ratios["accommodation"],
            "transport": usable * ratios["transport"],
            "food": usable * ratios["food"],
            "activities": usable * ratios["activities"],
            "safety_margin": safety_margin,
            "upsell_active": (total / duration > 250)
        }

    def _select_base_zone(self, preferences: List[str], budget: Dict, all_places: List[Dict]) -> str:
        """Choisit le meilleur point de départ (ville de base) selon les préférences."""
        norm_map = {
            'nature': ['nature', 'beach', 'nature_reserve'],
            'plage': ['beach', 'lake', 'waterfront'],
            'aventure': ['adventure', 'park'],
            'culture': ['culture', 'history', 'museum', 'historical_site'],
            'detente': ['luxury_hotel', 'spa', 'beach']
        }
        
        norm_prefs = []
        for p in preferences:
            p_l = p.lower()
            norm_prefs.extend(norm_map.get(p_l, [p_l]))
            
        zone_scores = {zone: 0 for zone in self.zones}
        
        # Compter les correspondances de lieux préférés par zone
        for place in all_places:
            city = place.get('city')
            if city in zone_scores:
                match_count = len(set(place['categories']) & set(norm_prefs))
                zone_scores[city] += match_count
                
        # Le budget influence aussi l'hébergement de départ (Cotonou favorisée pour les gros budgets)
        if budget.get('accommodation', 0) > 500:
            zone_scores['Cotonou'] = zone_scores.get('Cotonou', 0) + 15
            
        # Ville par défaut si tout est à zéro
        if sum(zone_scores.values()) == 0:
            return "Cotonou"
            
        return max(zone_scores, key=zone_scores.get)

    def _select_accommodation(self, zone: str, budget_per_night: float, profile: str, all_places: List[Dict]) -> Dict:
        """Recherche et sélectionne l'hôtel le plus adapté dans la zone cible."""
        hotels = [p for p in all_places if p.get('type') == 'hotel' and p.get('city') == zone]
        
        # Si aucun hôtel trouvé dans cette ville, élargir à tous les hôtels
        if not hotels:
            hotels = [p for p in all_places if p.get('type') == 'hotel']
            
        if not hotels:
            # Fallback absolu si aucun hôtel en DB
            return {
                "id": "fallback-acc",
                "name": f"Hôtel local - {zone}",
                "city": zone,
                "coordinates": BENIN_CITIES_COORDS.get(zone, {'lat': 6.36, 'lng': 2.4}),
                "description": "Hébergement local sélectionné par défaut.",
                "price_level": 2
            }
            
        # Trier selon le profil
        if profile == "Luxe":
            # Le profil Luxe recherche le plus grand standing et la meilleure popularité
            hotels = sorted(hotels, key=lambda x: (x['metadata'].get('comfort_level') == 'luxury', x.get('popularity_score', 0)), reverse=True)
        else:
            # Recherche du prix le plus proche du budget alloué par nuit
            # Le price_level * 30 donne une idée approximative du coût
            hotels = sorted(hotels, key=lambda x: abs((x.get('price_level', 1) * 30) - budget_per_night))
            
        return hotels[0]

    def _calculate_advanced_scores(self, days: List[Dict], budget_alloc: Dict, profile: str) -> Dict:
        """Calcule la fatigue et l'indice de satisfaction global."""
        total_satisfaction = 0.0
        total_fatigue = 0.0
        act_count = 0
        
        for day in days:
            for act in day['activities']:
                total_satisfaction += act.get('rating', 4.0)
                act_count += 1
            # 1h active = 10 points de fatigue
            total_fatigue += (day['total_active_time'] / 60.0) * 10.0
            
        sat_score = round((total_satisfaction / act_count * 20.0), 1) if act_count > 0 else 75.0
        
        # Bonus de satisfaction pour les clients Luxe avec budget activé
        if profile == "Luxe" and budget_alloc.get('upsell_active'):
            sat_score = min(sat_score + 5.0, 100.0)
            
        avg_fatigue = round(min(total_fatigue / len(days), 100.0), 1) if days else 30.0
        
        # Libellé de qualité
        quality_label = "Découverte Confortable"
        if profile == "Luxe":
            quality_label = "Prestige & Volupté"
        elif profile == "Backpacker":
            quality_label = "Authentique & Économique"
        elif avg_fatigue > 60:
            quality_label = "Aventure Intensive"
            
        return {
            "satisfaction_score": sat_score,
            "fatigue_index": avg_fatigue,
            "quality_label": quality_label
        }

    def _get_quality_badges(self, profile: str, scores: Dict) -> List[str]:
        """Génère des badges selon les résultats."""
        badges = [f"Profil {profile}"]
        if scores['satisfaction_score'] > 85:
            badges.append("Recommandé par MiWa")
        if scores['fatigue_index'] < 45:
            badges.append("Rythme Reposant")
        elif scores['fatigue_index'] > 70:
            badges.append("Exploration Complète")
        return badges

    def _get_security_and_local_advice(self, zone: str) -> Dict:
        """Retourne les conseils de sécurité et numéros d'urgence."""
        return {
            "emergency_numbers": {"Police": "117", "Ambulance": "112", "Pompiers": "118"},
            "safety_zones": ["Zones touristiques surveillées", "Hôtels référencés MiWa"],
            "cultural_tips": "Prévoyez toujours du cash (Francs CFA) pour les marchés locaux. Demandez l'autorisation avant de prendre des photos de personnes ou de sites sacrés.",
            "status": "Zone stable - Suivre les conseils habituels des guides locaux"
        }
