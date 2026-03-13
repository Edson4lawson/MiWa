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
                      mobility: str = "fixed"
                      ) -> Dict:
        # S'assurer que le budget est bien un float (et pas un Decimal venant d'une autre couche)
        try:
            total_budget = float(total_budget)
        except Exception:
            # En cas d'imprévu, on laisse tel quel pour ne pas tout casser, mais l'appel doit normalement être convertible
            pass

        # 1. Allocation Budgétaire SaaS MiWa
        budget_alloc = self._allocate_budget(total_budget, duration, travelers, premium)
        
        # 2. Choix du Point d'Ancrage (Zone & Logement)
        base_zone = self._select_base_zone(preferences, budget_alloc)
        accommodation = self._select_accommodation(base_zone, budget_alloc['accommodation'], premium)
        
        # 3. Génération de l'Itinéraire Temporel
        days = self._build_temporal_itinerary(duration, base_zone, preferences, budget_alloc, intensity, accommodation, premium, mobility)
        
        # 4. Calcul des Scores Prédictifs
        scores = self._calculate_advanced_scores(days, budget_alloc)
        
        return {
            "summary": {
                "base_zone": base_zone,
                "total_budget": total_budget,
                "estimated_real_cost": round(self._total_cost(days, budget_alloc), 2),
                "duration": duration,
                "travelers": travelers,
                "accommodation": accommodation,
                "scores": scores,
                "badges": ["4★+", "Signature Premium", "Adaptabilité Intelligente"]
            },
            "budget_breakdown": budget_alloc,
            "days": days
        }

    def _allocate_budget(self, total: float, duration: int, travelers: int, premium: bool) -> Dict:
        # Marge de sécurité de 10%
        safety_margin = total * 0.10
        usable = total - safety_margin
        
        # Ratios selon profil
        if premium:
            ratios = {"accommodation": 0.45, "transport": 0.20, "food": 0.15, "activities": 0.20}
        else:
            ratios = {"accommodation": 0.30, "transport": 0.25, "food": 0.25, "activities": 0.20}
            
        return {
            "accommodation": usable * ratios["accommodation"],
            "transport": usable * ratios["transport"],
            "food": usable * ratios["food"],
            "activities": usable * ratios["activities"],
            "safety_margin": safety_margin
        }

    def _get_db_connection(self):
        return pymysql.connect(**self.db_config, cursorclass=pymysql.cursors.DictCursor)

    def _select_base_zone(self, preferences: List[str], budget: Dict) -> str:
        # Normalisation des préférences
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
                    if row['city'] in zone_scores:
                        zone_scores[row['city']] += match_count
        finally:
            conn.close()

        if budget.get('accommodation', 0) > 500:
            zone_scores['Cotonou'] += 2
            
        return max(zone_scores, key=zone_scores.get)

    def _select_accommodation(self, zone: str, budget: float, premium: bool) -> Dict:
        conn = self._get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM places WHERE type = 'hotel' AND city = %s AND is_verified = 1", (zone,))
                options = cursor.fetchall()
                
                if not options:
                    cursor.execute("SELECT * FROM places WHERE type = 'hotel' AND is_verified = 1")
                    options = cursor.fetchall()
        finally:
            conn.close()

        if not options:
            return {
                "id": "fallback-acc",
                "name": f"Hôtel local à {zone}", 
                "price_per_night": budget / 7,
                "coords": {"lat": 6.36, "lng": 2.4}, 
                "comfort_level": "standard",
                "description": "Hôtel sélectionné pour son confort."
            }
        
        for opt in options:
            opt['coords'] = {"lat": float(opt['gps_lat']), "lng": float(opt['gps_lng'])}
            # Handle potential double encoding or already dict
            if isinstance(opt['metadata'], str):
                opt['metadata'] = json.loads(opt['metadata'])

        if premium:
            # Pour un gros budget, on sélectionne en priorité les hôtels étiquetés "luxe", puis les mieux notés, puis les plus chers
            options = sorted(options, key=lambda x: (x['metadata'].get('comfort_level') == 'luxury', x.get('popularity_score', 0), x['metadata'].get('price_per_night', 0)), reverse=True)
        else:
            options = sorted(options, key=lambda x: x['metadata'].get('price_per_night', 0))
            
        return options[0]

    def _build_temporal_itinerary(self, duration: int, zone: str, preferences: List[str], budget: Dict, intensity: str, accommodation: Dict, premium: bool, mobility: str) -> List[Dict]:
        conn = self._get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM places WHERE type != 'hotel' AND is_verified = 1 AND popularity_score >= 4.0")
                available_places = []
                for row in cursor.fetchall():
                    d = dict(row)
                    d['coords'] = {"lat": float(d['gps_lat']), "lng": float(d['gps_lng'])}
                    if d.get('popularity_score') is not None:
                        d['popularity_score'] = float(d['popularity_score'])
                    if d.get('price_level') is not None:
                        d['price_level'] = float(d['price_level'])
                    
                    if isinstance(d['metadata'], str):
                        meta = json.loads(d['metadata'])
                    else:
                        meta = d['metadata'] or {}
                    
                    d['categories'] = meta.get('categories', [])
                    d['avg_duration'] = meta.get('avg_duration', 60)
                    if 'price_level' not in d or d['price_level'] is None:
                        d['price_level'] = float(meta.get('price_level', 2))
                    available_places.append(d)
        finally:
            conn.close()
        
        itinerary = []
        used_ids = set()
        
        # Paramètres d'intensité
        slots_per_day = {"calm": 2, "balanced": 3, "high": 4}.get(intensity, 3)
        time_buffer = 120 # 2h de marge invisible en minutes
        
        
        # Point de départ du voyage
        current_pos = accommodation['coords']

        for d in range(1, duration + 1):
            day_slots = []
            
            # Si le voyageur est en mode 'fixed' (Hôtel fixe), il repart de son hôtel chaque jour.
            # S'il est en 'nomadic', il commence sa journée là où il a terminé la veille.
            if mobility == 'fixed' or d == 1:
                current_daily_start = accommodation['coords']
            else:
                current_daily_start = current_pos
                
            current_pos = current_daily_start
            
            total_travel_time = 0
            active_time = 0
            
            # Matin / Après-midi / Soir
            slots_names = ["Matin", "Midi", "Après-midi", "Soir"]
            
            # Ensure we don't exceed slots_per_day
            for i in range(min(slots_per_day, len(slots_names))):
                # Trouver la meilleure activité proche et pertinente
                best_match = self._find_best_next_activity(
                    current_pos, available_places, preferences, used_ids, budget['activities'] / (duration * slots_per_day), premium
                )
                
                # Si plus aucune activité n'est disponible (base de données trop petite pour un long séjour)
                if not best_match and len(used_ids) > 0:
                    used_ids.clear() # On autorise la revisite
                    best_match = self._find_best_next_activity(
                        current_pos, available_places, preferences, used_ids, budget['activities'] / (duration * slots_per_day), premium
                    )
                
                if best_match:
                    travel_time = self._estimate_travel_time(current_pos, best_match['coords'])
                    total_travel_time += travel_time
                    active_time += best_match['avg_duration']
                    
                    day_slots.append({
                        "slot": slots_names[i],
                        "activity": best_match,
                        "travel_time_from_prev": travel_time,
                        "duration": best_match['avg_duration']
                    })
                    used_ids.add(best_match['id'])
                    current_pos = best_match['coords']

            itinerary.append({
                "day": d,
                "slots": day_slots,
                "invisible_buffer": time_buffer,
                "total_active_time": active_time + total_travel_time,
                "daily_cost": sum(s['activity'].get('price_level', 1) * 20 for s in day_slots)
            })
            
        return itinerary

    def _find_best_next_activity(self, current_pos, places, prefs, used, max_cost, premium: bool = False):
        best_place = None
        best_score = -1
        
        # Mapping interne
        norm_map = {'nature': ['nature', 'beach'], 'plage': ['beach'], 'aventure': ['adventure'], 'culture': ['culture', 'history'], 'detente': ['luxury', 'beach']}
        expanded_prefs = []
        for p in prefs:
            p_l = p.lower()
            expanded_prefs.extend(norm_map.get(p_l, [p_l]))

        for p in places:
            if p['id'] in used: continue
            
            dist = self._estimate_distance(current_pos, p['coords'])
            
            # Pénalité sévère pour les grands écarts (empêcher d'aller de Cotonou au nord et revenir)
            dist_penalty = 0
            if dist > 50:
                dist_penalty = (dist - 50) * 15  # -15 points par km supplémentaire au-delà de 50km
                
            proximity_score = max(0, 100 - dist * 3)
            pref_score = len(set(p['categories']) & set(expanded_prefs)) * 25
            popularity = p.get('popularity_score', 4.0)
            price_level = p.get('price_level', 1)
            
            final_score = (proximity_score * 0.4) + (pref_score * 0.4) + (popularity * 10 * 0.2) - dist_penalty
            
            # Si premium (Gros budget: Premium ou Luxe), on booste énormément les lieux luxueux, chers et surtout très bien notés
            if premium:
                final_score += (popularity * 5) # Prime forte aux notes (5/5 = +25 pts)
                if 'luxury' in p['categories'] or price_level >= 3:
                    final_score += 40 # Méga boost pour garantir les meilleurs restaurants / lieux
            
            if final_score > best_score:
                best_score = final_score
                best_place = p
                
        return best_place

    def _estimate_distance(self, pos1, pos2):
        # Haversine simplifiée pour le Bénin
        return math.sqrt((pos1['lat'] - pos2['lat'])**2 + (pos1['lng'] - pos2['lng'])**2) * 111

    def _estimate_travel_time(self, pos1, pos2):
        dist = self._estimate_distance(pos1, pos2)
        return round((dist / 30) * 60 + 10) # 30km/h de moyenne + 10min de latence

    def _calculate_advanced_scores(self, days, budget_alloc):
        total_satisfaction = 0
        total_fatigue = 0
        
        for day in days:
            for s in day['slots']:
                total_satisfaction += s['activity'].get('popularity_score', 4)
            
            total_fatigue += day['total_active_time'] / 60 * 10 # 10 points par heure d'activité
            
        count = sum(len(d['slots']) for d in days)
        return {
            "satisfaction_score": round((total_satisfaction / count * 20), 1) if count > 0 else 0,
            "fatigue_index": round(min(total_fatigue / len(days), 100), 1) if days else 0,
            "quality_label": "4★+ Garanti"
        }

    def _total_cost(self, days, budget):
         # Assuming budget is a dict with keys for different budget categories
        return sum(d['daily_cost'] for d in days) + budget.get('accommodation', 0) + budget.get('transport', 0) + budget.get('food', 0)

