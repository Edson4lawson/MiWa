#!/usr/bin/env python3
"""
Test de la version corrigée de l'IA MiWa
"""

import sys
import json
from main_db_simple_fixed import MiWaDBPlanner

def test_fixed_version():
    """Tester la version corrigée de l'IA"""
    
    print("🔧 TEST DE LA VERSION CORRIGÉE DE L'IA MIWA")
    print("=" * 50)
    
    # Initialiser le planner corrigé
    planner = MiWaDBPlanner()
    
    print(f"📍 Total lieux chargés: {len(planner.places)}")
    
    # Test critique: Itinéraire long qui causait des répétitions
    print("\n🧪 TEST CRITIQUE: Itinéraire 7 jours, intensité haute")
    result = planner.generate_plan(
        budget=3000,
        duration=7,
        preferences=["adventure", "food", "culture"],
        travelers=2,
        premium=True,
        intensity="high",
        mobility="nomadic"
    )
    
    analyze_itinerary(result, "Test Critique")
    
    # Test avec peu de préférences
    print("\n🧪 TEST LIMITÉ: Itinéraire 5 jours, une seule préférence")
    result2 = planner.generate_plan(
        budget=2000,
        duration=5,
        preferences=["relax"],  # Une seule préférence
        travelers=1,
        premium=False,
        intensity="calm",
        mobility="fixed"
    )
    
    analyze_itinerary(result2, "Test Limité")
    
    # Test très court
    print("\n🧪 TEST COURT: Itinéraire 3 jours, préférences multiples")
    result3 = planner.generate_plan(
        budget=1500,
        duration=3,
        preferences=["culture", "beach", "food"],
        travelers=2,
        premium=False,
        intensity="balanced",
        mobility="fixed"
    )
    
    analyze_itinerary(result3, "Test Court")

def analyze_itinerary(result, test_name):
    """Analyser un itinéraire de la version corrigée"""
    
    print(f"\n📊 {test_name} - ANALYSE DE LA VERSION CORRIGÉE")
    print("-" * 50)
    
    if not result.get("success"):
        print("❌ ERREUR: L'itinéraire n'a pas été généré!")
        return
    
    summary = result["summary"]
    days = result["days"]
    
    print(f"📅 Durée: {summary['duration']} jours")
    print(f"🎯 Activités totales: {summary['total_activities']}")
    print(f"📍 Lieux utilisés: {summary['places_used']}")
    print(f"🔄 Lieux réutilisés: {summary['places_reused']}")
    print(f"📍 Lieux disponibles: {summary.get('available_places', 'N/A')}")
    print(f"💰 Coût estimé: {summary['estimated_real_cost']}€")
    
    # Extraire tous les lieux utilisés avec leurs IDs
    all_places = []
    place_ids = []
    
    for day in days:
        print(f"\n📍 Jour {day['day']}:")
        for activity in day["activities"]:
            place_name = activity["title"]
            place_id = activity.get("place_id", "unknown")
            location = activity["location"]
            
            all_places.append(place_name)
            place_ids.append(place_id)
            
            print(f"  • {place_name} ({location}) [ID: {place_id[:8]}...]")
    
    # Vérification stricte des répétitions
    print(f"\n🔍 VÉRIFICATION STRICTE DES RÉPÉTITIONS:")
    unique_places = list(set(all_places))
    repeated_places = []
    
    for place in unique_places:
        count = all_places.count(place)
        if count > 1:
            repeated_places.append((place, count))
    
    if repeated_places:
        print("❌ LIEUX RÉPÉTÉS DÉTECTÉS:")
        for place, count in repeated_places:
            print(f"  🔴 {place} - Répété {count} fois")
            # Trouver les jours où il apparaît
            for i, day in enumerate(days):
                for activity in day["activities"]:
                    if activity["title"] == place:
                        print(f"      → Jour {day['day']} ({activity['time']}) [ID: {activity.get('place_id', 'N/A')[:8]}...]")
    else:
        print("✅ AUCUNE RÉPÉTITION DÉTECTÉE - PARFAIT!")
    
    # Vérification par ID (plus fiable)
    unique_ids = set(place_ids)
    repeated_ids = []
    
    for place_id in unique_ids:
        count = place_ids.count(place_id)
        if count > 1:
            repeated_ids.append((place_id, count))
    
    if repeated_ids:
        print(f"\n❌ RÉPÉTITIONS PAR ID: {len(repeated_ids)} lieux")
        for place_id, count in repeated_ids:
            print(f"  🔴 ID {place_id[:8]}... - Répété {count} fois")
    else:
        print(f"\n✅ AUCUNE RÉPÉTITION PAR ID - EXCELLENT!")
    
    # Vérifier la diversité géographique
    print(f"\n🗺️  DIVERSITÉ GÉOGRAPHIQUE:")
    cities = [activity["location"] for day in days for activity in day["activities"]]
    unique_cities = list(set(cities))
    print(f"  • Villes visitées: {len(unique_cities)} ({', '.join(unique_cities)})")
    
    city_diversity_score = len(unique_cities) / len(days) * 100
    print(f"  • Score diversité: {city_diversity_score:.1f}%")
    
    if city_diversity_score >= 80:
        print("  ✅ EXCELLENTE DIVERSITÉ GÉOGRAPHIQUE")
    elif city_diversity_score >= 60:
        print("  ⚠️  BONNE DIVERSITÉ GÉOGRAPHIQUE")
    else:
        print("  ❌ FAIBLE DIVERSITÉ GÉOGRAPHIQUE")
    
    # Vérifier les types d'activités
    print(f"\n🎪 TYPES D'ACTIVITÉS:")
    activity_types = [activity["type"] for day in days for activity in day["activities"]]
    unique_types = list(set(activity_types))
    type_counts = {t: activity_types.count(t) for t in unique_types}
    
    for activity_type, count in type_counts.items():
        print(f"  • {activity_type}: {count} fois")
    
    type_diversity_score = len(unique_types) / len(activity_types) * 100
    print(f"  • Score diversité types: {type_diversity_score:.1f}%")
    
    # Score de qualité amélioré
    quality_score = calculate_enhanced_quality_score(result, repeated_places, len(unique_cities), len(unique_types))
    print(f"\n🏆 SCORE DE QUALITÉ AMÉLIORÉ: {quality_score}/100")
    
    if quality_score >= 90:
        print("✅ EXCELLENT ITINÉRAIRE - VERSION CORRIGÉE RÉUSSIE!")
    elif quality_score >= 75:
        print("⚠️  BON ITINÉRAIRE - AMÉLIORATIONS NOTABLES")
    elif quality_score >= 60:
        print("🟡 ITINÉRAIRE CORRECT - ENCORE DES PROGRÈS À FAIRE")
    else:
        print("❌ ITINÉRAIRE PROBLÉMATIQUE - NÉCESSITE PLUS DE CORRECTIONS")

def calculate_enhanced_quality_score(result, repeated_places, unique_cities, unique_types):
    """Calculer un score de qualité amélioré"""
    
    score = 100
    
    # Pénalités plus sévères pour les répétitions
    for place, count in repeated_places:
        score -= (count - 1) * 25  # -25 points par répétition (au lieu de 15)
    
    # Bonus pour la diversité géographique
    days = len(result["days"])
    city_diversity_ratio = unique_cities / days
    if city_diversity_ratio >= 0.8:
        score += 15  # Bonus pour excellente diversité
    elif city_diversity_ratio >= 0.6:
        score += 10
    elif city_diversity_ratio < 0.4:
        score -= 15  # Pénalité pour faible diversité
    
    # Bonus pour la diversité des types
    total_activities = result["summary"]["total_activities"]
    type_diversity_ratio = unique_types / total_activities
    if type_diversity_ratio >= 0.5:
        score += 10
    elif type_diversity_ratio >= 0.3:
        score += 5
    
    # Bonus pour l'absence totale de répétitions
    if len(repeated_places) == 0:
        score += 20
    
    return max(0, min(100, score))

if __name__ == "__main__":
    try:
        test_fixed_version()
        print("\n🎉 TEST DE LA VERSION CORRIGÉE TERMINÉ")
    except Exception as e:
        print(f"\n💥 ERREUR CRITIQUE: {e}")
        import traceback
        traceback.print_exc()
