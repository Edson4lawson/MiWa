"""
MiWa — Optimiseur d'Itinéraire (Algorithme 2-opt TSP)
Réorganise l'ordre des activités dans une journée pour minimiser les distances parcourues.
Remplace l'algorithme glouton par une approche d'optimisation locale.
"""
from typing import Dict, List, Tuple
from utils.geo import haversine


# ──────────────────────────────────────────────────────────────────────────────
# Algorithme 2-opt
# ──────────────────────────────────────────────────────────────────────────────

def total_distance(activities: List[Dict], start_pos: Dict) -> float:
    """
    Calcule la distance totale parcourue dans un ordre donné d'activités.

    Args:
        activities: liste ordonnée de lieux (avec 'coordinates')
        start_pos: position de départ (hôtel ou position initiale)
    Returns:
        Distance totale en km
    """
    if not activities:
        return 0.0

    def get_coords(place: Dict) -> Dict:
        return place.get('coordinates') or {
            'lat': place.get('gps_lat', 0),
            'lng': place.get('gps_lng', 0)
        }

    total = haversine(start_pos, get_coords(activities[0]))
    for i in range(len(activities) - 1):
        total += haversine(get_coords(activities[i]), get_coords(activities[i + 1]))
    return total


def two_opt(activities: List[Dict], start_pos: Dict, max_iterations: int = 100) -> List[Dict]:
    """
    Applique l'algorithme 2-opt pour optimiser l'ordre des activités.
    Réduit significativement les distances inutiles dans une journée.

    L'algorithme 2-opt : pour chaque paire (i, j), on teste si inverser
    le segment [i..j] réduit la distance totale. On itère jusqu'à stabilisation.

    Args:
        activities: liste des activités de la journée
        start_pos: position de départ (hôtel)
        max_iterations: nombre max d'itérations pour éviter les boucles infinies
    Returns:
        Liste réordonnée des activités (distance minimisée)
    """
    if len(activities) <= 2:
        return activities

    best = list(activities)
    best_distance = total_distance(best, start_pos)

    for _ in range(max_iterations):
        improved = False

        for i in range(len(best) - 1):
            for j in range(i + 2, len(best)):
                # Créer le nouvel ordre en inversant le segment [i+1 .. j]
                new_order = best[:i + 1] + list(reversed(best[i + 1:j + 1])) + best[j + 1:]
                new_distance = total_distance(new_order, start_pos)

                if new_distance < best_distance - 0.1:  # seuil de 0.1 km
                    best = new_order
                    best_distance = new_distance
                    improved = True
                    break  # redémarrer depuis le début après amélioration

            if improved:
                break

        if not improved:
            break  # convergence atteinte

    return best


def optimize_day_activities(
    activities: List[Dict],
    start_pos: Dict,
    respect_morning_first: bool = True
) -> Tuple[List[Dict], float, float]:
    """
    Point d'entrée principal : optimise l'ordre des activités d'une journée.

    Args:
        activities: activités de la journée
        start_pos: position de l'hôtel / point de départ
        respect_morning_first: si True, garde la 1ère activité en place (départ depuis l'hôtel)
    Returns:
        Tuple (activités optimisées, distance avant, distance après)
    """
    if len(activities) <= 1:
        return activities, 0.0, 0.0

    distance_before = total_distance(activities, start_pos)

    if respect_morning_first and len(activities) > 2:
        # Garder la première activité fixe (départ matinal depuis l'hôtel)
        first = [activities[0]]
        rest = two_opt(activities[1:], start_pos=_get_coords(activities[0]))
        optimized = first + rest
    else:
        optimized = two_opt(activities, start_pos)

    distance_after = total_distance(optimized, start_pos)

    return optimized, distance_before, distance_after


def _get_coords(place: Dict) -> Dict:
    """Extrait les coordonnées d'un lieu (robuste aux deux formats)."""
    return place.get('coordinates') or {
        'lat': place.get('gps_lat', 0),
        'lng': place.get('gps_lng', 0)
    }


def optimize_full_itinerary(days: List[Dict], hotel_coords: Dict) -> List[Dict]:
    """
    Optimise l'ordre des activités pour chaque journée de l'itinéraire complet.

    Args:
        days: liste des jours (chacun avec 'activities' et optionnellement 'accommodation')
        hotel_coords: coordonnées de l'hôtel de départ
    Returns:
        Itinéraire avec activités réordonnées dans chaque journée
    """
    optimized_days = []
    current_hotel = hotel_coords

    for day in days:
        activities = day.get('activities', [])

        if activities:
            optimized_acts, dist_before, dist_after = optimize_day_activities(
                activities, current_hotel
            )
            saving_km = round(dist_before - dist_after, 1)

            day_copy = dict(day)
            day_copy['activities'] = optimized_acts
            day_copy['optimization'] = {
                'distance_before_km': round(dist_before, 1),
                'distance_after_km': round(dist_after, 1),
                'saved_km': saving_km,
            }

            # Mettre à jour la position de l'hôtel pour le lendemain (mode nomade)
            if day.get('accommodation') and day['accommodation'].get('coords'):
                current_hotel = day['accommodation']['coords']

            optimized_days.append(day_copy)
        else:
            optimized_days.append(day)

    return optimized_days
