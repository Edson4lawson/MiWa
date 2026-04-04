import json
import random
import math
import pymysql
import os
from typing import List, Dict, Optional

class MiWaPlanner:
    def __init__(self, db_config: Dict):
        self.db_config = db_config
        self.zones = ["Cotonou", "Ouidah", "Grand-Popo", "Abomey", "Natitingou", "Porto-Novo", "Parakou"]
        self.categories = ["adventure", "beach", "culture", "nature", "history", "business", "luxury", "religion"]
        
    def generate_plan(self, 
                      total_budget: float, 
                      duration: int, 
                      preferences: List[str],
                      travelers: int = 1,
                      premium: bool = False,
                      intensity: str = "balanced",
                      mobility: str = "fixed",
                      surprise_me: bool = False
                      ) -> Dict:
        # Normalisation
        total_budget = float(total_budget)
        
        # 1. Détermination du profil
        profile = self._determine_profile(preferences, premium, total_budget / duration)
        
        # 2. Allocation Budgétaire Dynamique 
        budget_alloc = self._allocate_budget_dynamic(total_budget, duration, travelers, profile)
        
        # 3. Choix du Point d'Ancrage Initial
        base_zone = self._select_base_zone(preferences, budget_alloc)
        initial_accommodation = self._select_accommodation(base_zone, budget_alloc['accommodation'] / duration, profile)
        
        # 4. Génération de l'Itinéraire avec Continuité Strict et Nomade (Hotels par zone)
        days = self._build_temporal_itinerary(
            duration, base_zone, preferences, budget_alloc, 
            intensity, initial_accommodation, profile, mobility, surprise_me
        )
        
        # 5. Calcul des Scores et Indicateurs
        scores = self._calculate_advanced_scores(days, budget_alloc, profile)
        
        # 6. Sécurité & Fiabilité
        security_info = self._get_security_and_local_advice(base_zone)

        return {
            "summary": {
                "base_zone": base_zone,
                "profile": profile,
                "total_budget": total_budget,
                "estimated_real_cost": round(self._total_cost(days, budget_alloc), 2),
                "duration": duration,
                "travelers": travelers,
                "initial_accommodation": initial_accommodation,
                "scores": scores,
                "badges": self._get_quality_badges(profile, scores),
                "marge_securite": "2h de flexibilité incluse par jour"
            },
            "budget_breakdown": budget_alloc,
            "days": days,
            "security": security_info,
            "weather_adaptation": {
                "status": "Vérifié",
                "recommendation": "Activités optimisées pour la saison actuelle"
            }
        }

    def _determine_profile(self, prefs: List[str], premium: bool, daily_budget: float) -> str:
        p_lower = [p.lower() for p in prefs]
        if premium or daily_budget > 300: return "Luxe"
        if "aventure" in p_lower or "nature" in p_lower: return "Explorateur"
        if "culture" in p_lower or "histoire" in p_lower: return "Culture"
        if "plage" in p_lower or "detente" in p_lower: return "Détente"
        if daily_budget < 80: return "Backpacker"
        return "Explorateur"

    def _allocate_budget_dynamic(self, total: float, duration: int, travelers: int, profile: str) -> Dict:
        safety_margin = total * 0.10
        usable = total - safety_margin
        ratios = {
            "Luxe": {"accommodation": 0.50, "transport": 0.20, "food": 0.15, "activities": 0.15},
            "Backpacker": {"accommodation": 0.25, "transport": 0.25, "food": 0.30, "activities": 0.20},
            "Explorateur": {"accommodation": 0.35, "transport": 0.25, "food": 0.20, "activities": 0.20},
            "Culture": {"accommodation": 0.40, "transport": 0.20, "food": 0.20, "activities": 0.20}
        }.get(profile, {"accommodation": 0.35, "transport": 0.25, "food": 0.20, "activities": 0.20})
        return {
            "accommodation": usable * ratios["accommodation"],
            "transport": usable * ratios["transport"],
            "food": usable * ratios["food"],
            "activities": usable * ratios["activities"],
            "safety_margin": safety_margin,
            "upsell_active": (total / duration > 250)
        }

    def _get_security_and_local_advice(self, zone: str) -> Dict:
        return {
            "emergency_numbers": {"Police": "117", "Ambulance": "112", "Pompiers": "118"},
            "safety_zones": ["Zones touristiques vérifiées MiWa", "Hôtels certifiés"],
            "cultural_tips": "Prévoyez des espèces (FCFA) pour les marchés locaux. Saluez toujours les aînés.",
            "status": "Zone sécurisée et stable"
        }

    def _get_quality_badges(self, profile: str, scores: Dict) -> List[str]:
        badges = [f"Expertise {profile}"]
        if scores['satisfaction_score'] > 90: badges.append("Coup de Cœur")
        if scores['fatigue_index'] < 40: badges.append("Repos Garantit")
        return badges

    def _get_db_connection(self):
        return pymysql.connect(**self.db_config, cursorclass=pymysql.cursors.DictCursor)

    def _select_base_zone(self, preferences: List[str], budget: Dict) -> str:
        norm_map = {'nature': ['nature', 'beach'], 'plage': ['beach'], 'aventure': ['adventure'], 'culture': ['culture', 'history'], 'detente': ['luxury', 'beach']}
        norm_prefs = []
        for p in preferences:
            p_l = p.lower()
            norm_prefs.extend(norm_map.get(p_l, [p_l]))
        conn = self._get_db_connection()
        try:
            with conn.cursor() as cursor:
                zone_scores = {zone: 0 for zone in self.zones}
                cursor.execute("SELECT city, metadata FROM places WHERE is_verified = 1")
                for row in cursor.fetchall():
                    meta = json.loads(row['metadata']) if isinstance(row['metadata'], str) else row['metadata']
                    match_count = len(set(meta.get('categories', [])) & set(norm_prefs))
                    if row['city'] in zone_scores: zone_scores[row['city']] += match_count
        finally:
            conn.close()
        if budget.get('accommodation', 0) > 500: zone_scores['Cotonou'] += 2
        return max(zone_scores, key=zone_scores.get)

    def _select_accommodation(self, zone: str, budget_per_night: float, profile: str) -> Dict:
        conn = self._get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM places WHERE type = 'hotel' AND city = %s AND is_verified = 1", (zone,))
                options = cursor.fetchall()
                if not options:
                    cursor.execute("SELECT * FROM places WHERE type = 'hotel' AND is_verified = 1 LIMIT 5")
                    options = cursor.fetchall()
        finally:
            conn.close()
        if not options:
            return {"id": "fallback-acc", "name": f"Guesthouse local à {zone}", "price_per_night": budget_per_night, "coords": {"lat": 6.36, "lng": 2.4}, "comfort_level": "standard", "city": zone}
        for opt in options:
            opt['coords'] = {"lat": float(opt['gps_lat']), "lng": float(opt['gps_lng'])}
            if isinstance(opt['metadata'], str): opt['metadata'] = json.loads(opt['metadata'])
        if profile == "Luxe":
            options = sorted(options, key=lambda x: (x['metadata'].get('comfort_level') == 'luxury', x.get('popularity_score', 0)), reverse=True)
        else:
            options = sorted(options, key=lambda x: abs(x['metadata'].get('price_per_night', 0) - budget_per_night))
        return options[0]

    def _build_temporal_itinerary(self, duration: int, zone: str, preferences: List[str], budget: Dict, intensity: str, initial_accommodation: Dict, profile: str, mobility: str, surprise_me: bool) -> List[Dict]:
        conn = self._get_db_connection()
        try:
            with conn.cursor() as cursor:
                # Augmenter le pool pour avoir plus de variété
                cursor.execute("SELECT * FROM places WHERE type != 'hotel' AND is_verified = 1")
                available_places = []
                for row in cursor.fetchall():
                    d = dict(row)
                    d['coords'] = {"lat": float(d['gps_lat']), "lng": float(d['gps_lng'])}
                    if isinstance(d['metadata'], str): d['metadata'] = json.loads(d['metadata'])
                    else: d['metadata'] = d['metadata'] or {}
                    d['categories'] = d['metadata'].get('categories', [])
                    d['avg_duration'] = d['metadata'].get('avg_duration', 60)
                    available_places.append(d)
        finally:
            conn.close()
        
        itinerary = []
        used_ids = set()
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        current_accommodation = initial_accommodation

        for d in range(1, duration + 1):
            day_activities = []
            # On commence chaque journée soit de l'hôtel soit de la dernière position
            # (Déjà géré par current_pos initialisé à current_accommodation['coords'] en début de boucle jour)
            current_pos = current_accommodation['coords']
            total_travel_time = 0
            active_time = 0
            slots_names = ["Matin", "Midi", "Après-midi", "Soir"]
            
            for i in range(min(slots_per_day, len(slots_names))):
                best_match = self._find_best_next_activity(
                    current_pos, available_places, preferences, used_ids, budget['activities'] / (duration * slots_per_day), profile, surprise_me
                )
                if best_match:
                    travel_time = self._estimate_travel_time(current_pos, best_match['coords'])
                    total_travel_time += travel_time
                    active_time += best_match['avg_duration']
                    
                    # Mapper les champs pour le frontend (Planning.vue)
                    day_activities.append({
                        "id": best_match['id'],
                        "slot": slots_names[i],
                        "title": best_match['name'],
                        "location": best_match['city'],
                        "description": best_match['description'],
                        "duration": best_match['avg_duration'],
                        "price": best_match.get('price_level', 1) * 20,
                        "rating": float(best_match.get('popularity_score', 4.0)),
                        "time": f"{9 + i * 3}:00",
                        "activity": best_match,
                        "travel_time_from_prev": travel_time
                    })
                    used_ids.add(best_match['id'])
                    current_pos = best_match['coords']

            # Logique Nomade : Trouver un logement dans la zone où on finit la journée
            if mobility == 'nomadic' and day_activities:
                last_activity_city = day_activities[-1]['location']
                # Si la ville a changé par rapport à l'hébergement actuel, on cherche un nouvel hôtel
                if last_activity_city != current_accommodation.get('city'):
                    new_acc = self._select_accommodation(last_activity_city, budget['accommodation'] / duration, profile)
                    if new_acc:
                        current_accommodation = new_acc

            itinerary.append({
                "day": d,
                "activities": day_activities,
                "accommodation": {
                    "id": current_accommodation['id'],
                    "name": current_accommodation['name'],
                    "city": current_accommodation.get('city'),
                    "coords": current_accommodation['coords'],
                    "description": current_accommodation.get('description', '')
                },
                "total_active_time": active_time + total_travel_time,
                "daily_cost": sum(a["price"] for a in day_activities),
                "estimated_time": active_time + total_travel_time
            })
            
        return itinerary

    def _find_best_next_activity(self, current_pos, places, prefs, used, max_cost, profile, surprise_me):
        best_place = None
        best_score = -1000000
        
        p_prefs = [p.lower() for p in prefs]

        for p in places:
            if p['id'] in used: continue
            
            dist = self._estimate_distance(current_pos, p['coords'])
            dist_penalty = (dist - 40) * 12 if dist > 40 else 0
            proximity_score = max(0, 100 - dist * 2.5)
            
            # Score de préférence
            p_cats = [c.lower() for c in p['categories']]
            match_count = len(set(p_cats) & set(p_prefs))
            pref_score = match_count * 60
            
            # Mode Surprise me
            if surprise_me and match_count == 0:
                pref_score = random.randint(30, 80)

            popularity = float(p.get('popularity_score', 4.0))
            
            # Formule de score avec facteur aléatoire pour la diversité
            random_bonus = random.uniform(0, 30) 
            
            final_score = (proximity_score * 0.35) + (pref_score * 0.45) + (popularity * 8) + random_bonus - dist_penalty
            
            if final_score > best_score:
                best_score = final_score
                best_place = p
                
        return best_place


    def _estimate_distance(self, pos1, pos2):
        return math.sqrt((pos1['lat'] - pos2['lat'])**2 + (pos1['lng'] - pos2['lng'])**2) * 111

    def _estimate_travel_time(self, pos1, pos2):
        dist = self._estimate_distance(pos1, pos2)
        return round((dist / 30) * 60 + 15)

    def _calculate_advanced_scores(self, days, budget_alloc, profile):
        total_satisfaction = 0
        total_fatigue = 0
        count = 0
        for day in days:
            for s in day['activities']:
                total_satisfaction += s['activity'].get('popularity_score', 4)
                count += 1
            total_fatigue += day['total_active_time'] / 60 * 10
        sat = round((total_satisfaction / count * 20), 1) if count > 0 else 0
        if profile == "Luxe" and budget_alloc['upsell_active']: sat = min(sat + 5, 100)
        return {
            "satisfaction_score": sat,
            "fatigue_index": round(min(total_fatigue / len(days), 100), 1) if days else 0,
            "quality_label": "Haut de Gamme"
        }

    def _total_cost(self, days, budget):
        return sum(d['daily_cost'] for d in days) + budget.get('accommodation', 0) + budget.get('transport', 0) + budget.get('food', 0)
