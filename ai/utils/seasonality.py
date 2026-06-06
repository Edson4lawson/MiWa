"""
MiWa — Module de Saisonnalité et Météo pour le Bénin
Adapte l'IA aux contraintes saisonnières réelles du terrain
"""
from datetime import datetime
from typing import Dict, List, Optional, Tuple


# ──────────────────────────────────────────────────────────────────────────────
# Données saisonnières du Bénin
# ──────────────────────────────────────────────────────────────────────────────

BENIN_SEASONS = {
    # Mois: (nom_saison, praticabilité_routes 0-1, température_index, événements)
    1:  ("Saison sèche",        1.0, 0.8, ["Fête du Vaudou (10 jan)", "Fête Nationale Vaudou"]),
    2:  ("Saison sèche",        1.0, 0.8, ["Festival International de Ouidah"]),
    3:  ("Pré-saison pluies",   0.9, 0.7, ["Harmattan finissant"]),
    4:  ("Grandes pluies (1)",  0.75, 0.6, []),
    5:  ("Grandes pluies (1)",  0.70, 0.6, []),
    6:  ("Grandes pluies (1)",  0.60, 0.65, []),
    7:  ("Petite saison sèche", 0.80, 0.7, []),
    8:  ("Grandes pluies (2)",  0.55, 0.6, []),
    9:  ("Grandes pluies (2)",  0.50, 0.65, []),
    10: ("Fin pluies",          0.75, 0.7, []),
    11: ("Saison sèche",        0.95, 0.8, []),
    12: ("Saison sèche",        1.0, 0.75, ["Fêtes de fin d'année", "Réveillon Cotonou"]),
}

# Villes du nord : pénalisées en saison des pluies (routes difficiles)
NORTHERN_CITIES = {"Natitingou", "Parakou", "Djougou", "Péhunco", "Kandi", "Ségbana"}

# Villes côtières : avantagées en toute saison (accessibilité)
COASTAL_CITIES = {"Cotonou", "Grand-Popo", "Ouidah", "Porto-Novo", "Lokossa"}

# Mois optimaux par type d'activité
OPTIMAL_MONTHS = {
    "beach":          [11, 12, 1, 2],       # Saison sèche, mer calme
    "culture":        [1, 2, 11, 12],       # Festivals, routes praticables
    "adventure":      [11, 12, 1, 2, 3],    # Avant les pluies
    "nature_reserve": [12, 1, 2, 11],       # Végétation sèche, animaux visibles
    "religion":       [1, 2],               # Fête du Vaudou
    "historical_site":[1, 2, 11, 12],
    "market":         [1, 2, 12],           # Marchés animés en saison sèche
}


def get_current_season(month: Optional[int] = None) -> Dict:
    """
    Retourne les informations de la saison actuelle ou du mois donné.

    Args:
        month: numéro du mois (1-12), None = mois actuel
    Returns:
        dict avec nom, praticabilite, temperature_index, evenements
    """
    if month is None:
        month = datetime.now().month

    season_data = BENIN_SEASONS.get(month, ("Inconnue", 0.8, 0.7, []))
    return {
        "month": month,
        "name": season_data[0],
        "road_practicability": season_data[1],
        "temperature_index": season_data[2],
        "events": season_data[3],
        "is_rainy": season_data[1] < 0.75,
    }


def get_season_factor(place: Dict, month: Optional[int] = None) -> float:
    """
    Retourne un facteur multiplicatif (0.3 - 1.2) appliqué au score d'un lieu
    selon la saison. Pénalise les lieux difficiles d'accès et valorise les
    lieux correspondant à des événements.

    Args:
        place: dict du lieu (avec 'city', 'type', 'metadata')
        month: mois cible (None = mois actuel)
    Returns:
        Facteur saison entre 0.3 et 1.2
    """
    if month is None:
        month = datetime.now().month

    season = get_current_season(month)
    city = place.get('city', '')
    place_type = place.get('type', '')

    factor = 1.0

    # Pénalité pour le nord en saison des pluies
    if city in NORTHERN_CITIES and season["is_rainy"]:
        factor *= 0.4  # Forte pénalité : routes bouclées

    # Bonus pour les villes côtières
    if city in COASTAL_CITIES:
        factor *= 1.05

    # Bonus pour les activités en saison optimale
    optimal = OPTIMAL_MONTHS.get(place_type, [])
    if month in optimal:
        factor *= 1.15

    # Bonus pour les événements du mois
    if season["events"] and place_type in ('religious_site', 'cultural_center', 'monument'):
        factor *= 1.2

    # Pénalité générale pour les pluies (visitabilité réduite)
    if season["is_rainy"]:
        factor *= season["road_practicability"]

    return min(max(factor, 0.3), 1.2)


def get_season_recommendations(month: Optional[int] = None) -> Dict:
    """
    Retourne des recommandations textuelles pour la saison donnée.

    Args:
        month: numéro du mois
    Returns:
        dict avec recommandations utilisateur
    """
    if month is None:
        month = datetime.now().month

    season = get_current_season(month)

    tips = []

    if season["is_rainy"]:
        tips.append("Prévoyez des vêtements imperméables et des chaussures fermées.")
        tips.append("Les routes vers le nord peuvent être impraticables — vérifiez avant de partir.")
        tips.append("Les activités en intérieur (musées, marchés couverts) sont à privilégier.")
    else:
        tips.append("Saison idéale pour explorer le Bénin ! Routes praticables, temps ensoleillé.")
        tips.append("Protégez-vous du soleil (chapeau, crème solaire) surtout au nord.")

    if season["events"]:
        tips.append(f"Événements culturels ce mois : {', '.join(season['events'])}")

    return {
        "season_name": season["name"],
        "status": "Conditions favorables ✅" if not season["is_rainy"] else "Saison des pluies ⚠️",
        "road_condition": f"Praticabilité des routes : {int(season['road_practicability'] * 100)}%",
        "tips": tips,
        "events": season["events"],
        "recommendation": "Activités optimisées pour la saison actuelle" if not season["is_rainy"] else "Itinéraire adapté aux contraintes de la saison des pluies",
    }
