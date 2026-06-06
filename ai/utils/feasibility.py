"""
MiWa — Module de Faisabilité Horaire
Valide qu'un itinéraire journalier est physiquement réalisable
"""
from typing import Dict, List, Tuple, Optional
from utils.geo import estimate_travel_time


# ──────────────────────────────────────────────────────────────────────────────
# Constantes horaires
# ──────────────────────────────────────────────────────────────────────────────

DAY_START_MINUTES = 8 * 60       # 08h00
DAY_END_MINUTES   = 22 * 60      # 22h00
BUFFER_MINUTES    = 15           # Marge entre activités (temps de préparation)
MAX_TRAVEL_PER_DAY_KM = 300      # Distance max raisonnable par jour


def minutes_to_hhmm(total_minutes: int) -> str:
    """Convertit des minutes en format HH:MM."""
    h = total_minutes // 60
    m = total_minutes % 60
    return f"{h:02d}:{m:02d}"


def is_day_feasible(activities: List[Dict], travel_times: List[int]) -> Tuple[bool, str]:
    """
    Vérifie qu'une journée d'activités est physiquement réalisable.
    Prend en compte les temps de trajet et les durées d'activités.

    Args:
        activities: liste de dicts avec 'duration' (en minutes), 'title'
        travel_times: liste des temps de trajet entre activités (en minutes)
                      travel_times[0] = temps depuis l'hôtel vers activité 0
                      travel_times[i] = temps depuis activité i-1 vers activité i
    Returns:
        (bool: est faisable, str: message explicatif)
    """
    current_time = DAY_START_MINUTES

    for i, activity in enumerate(activities):
        # Ajouter le temps de trajet
        travel = travel_times[i] if i < len(travel_times) else 0
        current_time += travel + BUFFER_MINUTES

        # Vérifier qu'on peut commencer l'activité
        if current_time > DAY_END_MINUTES:
            return False, (
                f"Impossible d'atteindre '{activity.get('title', '?')}' avant 22h00 "
                f"(arrivée prévue : {minutes_to_hhmm(current_time)})"
            )

        # Ajouter la durée de l'activité
        duration = activity.get('duration', 60)
        current_time += duration

        if current_time > DAY_END_MINUTES:
            return False, (
                f"L'activité '{activity.get('title', '?')}' se terminerait à "
                f"{minutes_to_hhmm(current_time)}, après 22h00"
            )

    return True, f"Journée faisable. Fin estimée : {minutes_to_hhmm(current_time)}"


def build_schedule(activities: List[Dict], travel_times: List[int]) -> List[Dict]:
    """
    Construit le planning horaire précis d'une journée.

    Args:
        activities: liste des activités avec 'duration'
        travel_times: temps de trajet entre activités
    Returns:
        Liste d'activités enrichies avec 'time', 'end_time', 'travel_time'
    """
    current_time = DAY_START_MINUTES
    scheduled = []

    for i, activity in enumerate(activities):
        travel = travel_times[i] if i < len(travel_times) else 0
        current_time += travel + BUFFER_MINUTES

        act = dict(activity)
        act['time'] = minutes_to_hhmm(current_time)
        act['travel_time_from_prev'] = travel

        duration = activity.get('duration', 60)
        current_time += duration
        act['end_time'] = minutes_to_hhmm(current_time)

        scheduled.append(act)

    return scheduled


def filter_feasible_activities(
    candidate_activities: List[Dict],
    current_time_minutes: int,
    travel_time_to_next: int,
    remaining_slots: int
) -> List[Dict]:
    """
    Filtre les activités candidates pour ne garder que celles
    qui peuvent être intégrées dans le temps restant de la journée.

    Args:
        candidate_activities: liste des lieux candidats
        current_time_minutes: heure actuelle en minutes depuis minuit
        travel_time_to_next: temps de trajet pour atteindre le lieu
        remaining_slots: nombre de slots restants dans la journée
    Returns:
        Sous-liste des activités faisables
    """
    feasible = []
    time_needed = travel_time_to_next + BUFFER_MINUTES

    for act in candidate_activities:
        duration = act.get('avg_duration', act.get('duration', 60))
        end_time = current_time_minutes + time_needed + duration

        # Garder de la marge pour les activités suivantes (30 min minimum par slot restant)
        margin = (remaining_slots - 1) * 30 if remaining_slots > 1 else 0

        if end_time + margin <= DAY_END_MINUTES:
            feasible.append(act)

    return feasible


def get_daily_stats(activities: List[Dict], travel_times: List[int]) -> Dict:
    """
    Calcule les statistiques de la journée.

    Args:
        activities: liste des activités
        travel_times: temps de trajet
    Returns:
        dict avec total_travel, total_active, total_cost, feasibility
    """
    total_travel = sum(travel_times)
    total_active = sum(a.get('duration', 60) for a in activities)
    total_cost = sum(a.get('price', 0) for a in activities)

    feasible, message = is_day_feasible(activities, travel_times)

    return {
        "total_travel_minutes": total_travel,
        "total_active_minutes": total_active,
        "total_minutes": total_travel + total_active,
        "total_hours": round((total_travel + total_active) / 60, 1),
        "total_cost": total_cost,
        "is_feasible": feasible,
        "feasibility_message": message,
    }
