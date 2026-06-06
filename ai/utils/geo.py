"""
MiWa — Utilitaires géographiques
Formules précises pour le calcul de distances au Bénin
"""
import math
from typing import Dict, List, Tuple


def haversine(pos1: Dict, pos2: Dict) -> float:
    """
    Calcule la distance en km entre deux points GPS via la formule Haversine exacte.
    Remplace l'ancienne approximation euclidienne qui introduisait ~15% d'erreur.

    Args:
        pos1: dict avec clés 'lat' et 'lng'
        pos2: dict avec clés 'lat' et 'lng'
    Returns:
        Distance en kilomètres (float)
    """
    R = 6371.0  # Rayon moyen de la Terre en km

    lat1 = math.radians(float(pos1['lat']))
    lon1 = math.radians(float(pos1['lng']))
    lat2 = math.radians(float(pos2['lat']))
    lon2 = math.radians(float(pos2['lng']))

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))

    return R * c


def estimate_travel_time(pos1: Dict, pos2: Dict, speed_kmh: float = 50.0) -> int:
    """
    Estime le temps de trajet entre deux points en minutes.
    Vitesse par défaut = 50 km/h (routes béninoises, incluant stops)

    Args:
        pos1, pos2: dicts avec 'lat', 'lng'
        speed_kmh: vitesse moyenne en km/h
    Returns:
        Temps de trajet en minutes (int)
    """
    distance = haversine(pos1, pos2)
    # +15 min de marge pour les aléas (trafic, checkpoints)
    base_time = (distance / speed_kmh) * 60
    return int(round(base_time + 15))


def cluster_places_by_proximity(places: List[Dict], radius_km: float = 30.0) -> List[List[Dict]]:
    """
    Regroupe les lieux géographiquement proches en clusters.
    Utile pour optimiser la planification journalière.

    Args:
        places: liste de lieux (avec coordonnées)
        radius_km: rayon de clustering en km
    Returns:
        Liste de clusters (listes de lieux)
    """
    if not places:
        return []

    clusters = []
    assigned = set()

    for i, place in enumerate(places):
        if i in assigned:
            continue

        cluster = [place]
        assigned.add(i)

        for j, other in enumerate(places):
            if j in assigned:
                continue
            coords_a = place.get('coordinates') or {'lat': place.get('gps_lat', 0), 'lng': place.get('gps_lng', 0)}
            coords_b = other.get('coordinates') or {'lat': other.get('gps_lat', 0), 'lng': other.get('gps_lng', 0)}
            if haversine(coords_a, coords_b) <= radius_km:
                cluster.append(other)
                assigned.add(j)

        clusters.append(cluster)

    return clusters


def get_centroid(places: List[Dict]) -> Dict:
    """
    Calcule le centroïde géographique d'un groupe de lieux.

    Args:
        places: liste de lieux avec coordonnées
    Returns:
        dict {'lat': float, 'lng': float}
    """
    if not places:
        return {'lat': 6.5, 'lng': 2.5}  # Centre Bénin par défaut

    lats = []
    lngs = []
    for p in places:
        coords = p.get('coordinates') or {'lat': p.get('gps_lat', 0), 'lng': p.get('gps_lng', 0)}
        lats.append(float(coords['lat']))
        lngs.append(float(coords['lng']))

    return {
        'lat': sum(lats) / len(lats),
        'lng': sum(lngs) / len(lngs)
    }


# Coordonnées de référence des villes principales du Bénin
BENIN_CITIES_COORDS = {
    'Cotonou':     {'lat': 6.3654, 'lng': 2.4183},
    'Porto-Novo':  {'lat': 6.4969, 'lng': 2.6283},
    'Parakou':     {'lat': 9.3371, 'lng': 2.6279},
    'Natitingou':  {'lat': 10.3039, 'lng': 1.3803},
    'Abomey':      {'lat': 7.1833, 'lng': 1.9833},
    'Ouidah':      {'lat': 6.3601, 'lng': 2.0833},
    'Grand-Popo':  {'lat': 6.2833, 'lng': 1.8167},
    'Djougou':     {'lat': 9.7014, 'lng': 1.6661},
    'Bohicon':     {'lat': 7.1667, 'lng': 2.0667},
    'Lokossa':     {'lat': 6.6425, 'lng': 1.7175},
}
