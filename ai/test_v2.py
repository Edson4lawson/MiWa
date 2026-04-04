#!/usr/bin/env python3
"""
Test de la version V2 avec diversité géographique garantie
"""

import sys
import json
from main_db_simple_v2 import MiWaDBPlannerV2

def test_v2_version():
    """Tester la version V2 avec diversité garantie"""
    
    print("🌍 TEST DE LA VERSION V2 - DIVERSITÉ GARANTIE")
    print("=" * 50)
    
    # Initialiser le planner V2
    planner = MiWaDBPlannerV2()
    
    print(f"📍 Total lieux chargés: {len(planner.places)}")
    print(f"🏙️  Total villes chargées: {len(planner.places_by_city)}")
    print(f"🌍 Villes disponibles: {', '.join(list(planner.places_by_city.keys())[:10])}...")
    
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
    
    analyze_v2_itinerary(result, "Test Critique")
    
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
    
    analyze_v2_itinerary(result2, "Test Limité")
    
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
    
    analyze_v2_itinerary(result3, "Test Court")

def analyze_v2_itinerary(result, test_name):
    """Analyser un itinéraire de la version V2"""
    
    print(f"\n📊 {test_name} - ANALYSE VERSION V2")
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
    print(f"🏙️  Villes visitées: {summary['cities_visited']}")
    print(f"🌍 Diversité géographique: {summary['geographic_diversity']*100:.1f}%")
    print(f"📍 Lieux disponibles: {summary.get('available_places', 'N/A')}")
    print(f"🏙️  Villes disponibles: {summary.get('available_cities', 'N/A')}")
    print(f"💰 Coût estimé: {summary['estimated_real_cost']}€")
    
    # Afficher les villes visitées
    print(f"\n🗺️  VILLES VISITÉES: {', '.join(summary['cities_list'])}")
    
    # Afficher l'itinéraire jour par jour
    for day in days:
        cities_str = ', '.join(day['cities_visited'])
        print(f"\n📍 Jour {day['day']}: {cities_str}")
        for activity in day["activities"]:
            print(f"  • {activity['title']} ({activity['location']}) [{activity['time']}]")
    
    # Vérification stricte des répétitions
    print(f"\n🔍 VÉRIFICATION DES RÉPÉTITIONS:")
    all_place_ids = []
    all_place_names = []
    
    for day in days:
        for activity in day["activities"]:
            all_place_ids.append(activity.get("place_id"))
            all_place_names.append(activity["title"])
    
    unique_ids = set(all_place_ids)
    unique_names = set(all_place_names)
    
    repeated_ids = len(all_place_ids) - len(unique_ids)
    repeated_names = len(all_place_names) - len(unique_names)
    
    print(f"  • IDs répétés: {repeated_ids}")
    print(f"  • Noms répétés: {repeated_names}")
    
    if repeated_ids == 0 and repeated_names == 0:
        print("  ✅ AUCUNE RÉPÉTITION - PARFAIT!")
    else:
        print("  ❌ RÉPÉTITIONS DÉTECTÉES!")
        # Afficher les répétitions
        name_counts = {}
        for name in all_place_names:
            name_counts[name] = name_counts.get(name, 0) + 1
        
        for name, count in name_counts.items():
            if count > 1:
                print(f"    🔴 {name}: {count} fois")
    
    # Vérifier la diversité géographique
    print(f"\n🗺️  ANALYSE DE LA DIVERSITÉ GÉOGRAPHIQUE:")
    cities_per_day = []
    for day in days:
        cities_per_day.append(len(day['cities_visited']))
        print(f"  • Jour {day['day']}: {len(day['cities_visited'])} villes ({', '.join(day['cities_visited'])})")
    
    avg_cities_per_day = sum(cities_per_day) / len(cities_per_day)
    print(f"  • Moyenne: {avg_cities_per_day:.1f} villes/jour")
    
    if avg_cities_per_day >= 2:
        print("  ✅ EXCELLENTE DIVERSITÉ GÉOGRAPHIQUE")
    elif avg_cities_per_day >= 1.5:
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
    
    # Score de qualité V2
    quality_score = calculate_v2_quality_score(result, repeated_ids + repeated_names, summary['cities_visited'], len(unique_types))
    print(f"\n🏆 SCORE DE QUALITÉ V2: {quality_score}/100")
    
    if quality_score >= 90:
        print("✅ EXCELLENT ITINÉRAIRE - VERSION V2 RÉUSSIE!")
    elif quality_score >= 75:
        print("⚠️  BON ITINÉRAIRE - V2 AMÉLIORÉE")
    elif quality_score >= 60:
        print("🟡 ITINÉRAIRE CORRECT - V2 FONCTIONNELLE")
    else:
        print("❌ ITINÉRAIRE PROBLÉMATIQUE - V2 NÉCESSITE PLUS DE TRAVAIL")

def calculate_v2_quality_score(result, repetitions, unique_cities, unique_types):
    """Calculer un score de qualité pour la version V2"""
    
    score = 100
    
    # Pénalités pour les répétitions (très sévères)
    score -= repetitions * 30  # -30 points par répétition
    
    # Bonus pour la diversité géographique
    days = result["summary"]["duration"]
    city_diversity_ratio = unique_cities / days
    if city_diversity_ratio >= 2.0:
        score += 20  # Bonus exceptionnel pour excellente diversité
    elif city_diversity_ratio >= 1.5:
        score += 15  # Bonus pour très bonne diversité
    elif city_diversity_ratio >= 1.0:
        score += 10  # Bonus pour bonne diversité
    elif city_diversity_ratio < 0.5:
        score -= 20  # Pénalité sévère pour faible diversité
    
    # Bonus pour la diversité des types
    total_activities = result["summary"]["total_activities"]
    type_diversity_ratio = unique_types / total_activities
    if type_diversity_ratio >= 0.5:
        score += 15
    elif type_diversity_ratio >= 0.3:
        score += 10
    elif type_diversity_ratio < 0.2:
        score -= 10
    
    # Bonus pour l'absence totale de répétitions
    if repetitions == 0:
        score += 25
    
    # Bonus pour le nombre de villes visitées
    if unique_cities >= days * 1.5:
        score += 15  # Excellent
    elif unique_cities >= days:
        score += 10  # Bon
    
    return max(0, min(100, score))

if __name__ == "__main__":
    try:
        test_v2_version()
        print("\n🎉 TEST DE LA VERSION V2 TERMINÉ")
    except Exception as e:
        print(f"\n💥 ERREUR CRITIQUE: {e}")
        import traceback
        traceback.print_exc()
