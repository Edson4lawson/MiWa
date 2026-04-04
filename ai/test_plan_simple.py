#!/usr/bin/env python3
"""
Test script pour vérifier les itinéraires générés par l'IA MiWa
"""

import sys
import json
from main_db_simple import MiWaDBPlanner

def test_itinerary_generation():
    """Tester la génération d'itinéraires et vérifier les répétitions"""
    
    print("🔍 DIAGNOSTIC COMPLET DE L'IA MIWA")
    print("=" * 50)
    
    # Initialiser le planner
    planner = MiWaDBPlanner()
    
    print(f"📍 Total lieux chargés: {len(planner.places)}")
    
    if len(planner.places) == 0:
        print("❌ ERREUR: Aucun lieu chargé depuis la base de données!")
        return False
    
    # Afficher quelques lieux pour vérification
    print("\n🗺️  Exemples de lieux disponibles:")
    for i, place in enumerate(planner.places[:5]):
        print(f"  {i+1}. {place['name']} ({place['city']}) - ID: {place['id']}")
    
    # Test 1: Itinéraire court (3 jours)
    print("\n🧪 TEST 1: Itinéraire 3 jours, intensité équilibrée")
    result1 = planner.generate_plan(
        budget=1500,
        duration=3,
        preferences=["culture", "beach"],
        travelers=2,
        premium=False,
        intensity="balanced",
        mobility="fixed"
    )
    
    analyze_itinerary(result1, "Test 1")
    
    # Test 2: Itinéraire long (7 jours)
    print("\n🧪 TEST 2: Itinéraire 7 jours, intensité haute")
    result2 = planner.generate_plan(
        budget=3000,
        duration=7,
        preferences=["adventure", "food", "culture"],
        travelers=2,
        premium=True,
        intensity="high",
        mobility="nomadic"
    )
    
    analyze_itinerary(result2, "Test 2")
    
    # Test 3: Itinéraire avec peu de préférences
    print("\n🧪 TEST 3: Itinéraire 5 jours, préférences limitées")
    result3 = planner.generate_plan(
        budget=2000,
        duration=5,
        preferences=["relax"],  # Une seule préférence
        travelers=1,
        premium=False,
        intensity="calm",
        mobility="fixed"
    )
    
    analyze_itinerary(result3, "Test 3")
    
    return True

def analyze_itinerary(result, test_name):
    """Analyser un itinéraire pour détecter les problèmes"""
    
    print(f"\n📊 {test_name} - ANALYSE DÉTAILLÉE")
    print("-" * 40)
    
    if not result.get("success"):
        print("❌ ERREUR: L'itinéraire n'a pas été généré avec succès!")
        return
    
    summary = result["summary"]
    days = result["days"]
    
    print(f"📅 Durée: {summary['duration']} jours")
    print(f"🎯 Activités totales: {summary['total_activities']}")
    print(f"📍 Lieux utilisés: {summary['places_used']}")
    print(f"🔄 Lieux réutilisés: {summary['places_reused']}")
    print(f"💰 Coût estimé: {summary['estimated_real_cost']}€")
    
    # Extraire tous les lieux utilisés
    all_places = []
    place_ids = []
    
    for day in days:
        print(f"\n📍 Jour {day['day']}:")
        for activity in day["activities"]:
            place_name = activity["title"]
            place_id = activity.get("place_id", "unknown")
            
            all_places.append(place_name)
            place_ids.append(place_id)
            
            print(f"  • {place_name} ({activity['location']})")
    
    # Vérifier les répétitions
    print(f"\n🔍 VÉRIFICATION DES RÉPÉTITIONS:")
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
                        print(f"      → Jour {day['day']} ({activity['time']})")
    else:
        print("✅ AUCUNE RÉPÉTITION DÉTECTÉE")
    
    # Vérifier la diversité géographique
    print(f"\n🗺️  DIVERSITÉ GÉOGRAPHIQUE:")
    cities = [activity["location"] for day in days for activity in day["activities"]]
    unique_cities = list(set(cities))
    print(f"  • Villes visitées: {len(unique_cities)} ({', '.join(unique_cities)})")
    
    if len(unique_cities) < len(days):
        print("  ⚠️  PEU DE DIVERSITÉ GÉOGRAPHIQUE")
    else:
        print("  ✅ BONNE DIVERSITÉ GÉOGRAPHIQUE")
    
    # Vérifier les types d'activités
    print(f"\n🎪 TYPES D'ACTIVITÉS:")
    activity_types = [activity["type"] for day in days for activity in day["activities"]]
    unique_types = list(set(activity_types))
    type_counts = {t: activity_types.count(t) for t in unique_types}
    
    for activity_type, count in type_counts.items():
        print(f"  • {activity_type}: {count} fois")
    
    # Score de qualité
    quality_score = calculate_quality_score(result, repeated_places, len(unique_cities))
    print(f"\n🏆 SCORE DE QUALITÉ: {quality_score}/100")
    
    if quality_score >= 80:
        print("✅ EXCELLENT ITINÉRAIRE")
    elif quality_score >= 60:
        print("⚠️  ITINÉRAIRE CORRECT MAIS AMÉLIORABLE")
    else:
        print("❌ ITINÉRAIRE PROBLÉMATIQUE")

def calculate_quality_score(result, repeated_places, unique_cities):
    """Calculer un score de qualité pour l'itinéraire"""
    
    score = 100
    
    # Pénalité pour les répétitions
    for place, count in repeated_places:
        score -= (count - 1) * 15  # -15 points par répétition
    
    # Pénalité pour le manque de diversité géographique
    days = len(result["days"])
    if unique_cities < days / 2:
        score -= 20
    
    # Bonus pour la diversité des types
    activity_types = [activity["type"] for day in result["days"] for activity in day["activities"]]
    unique_types = len(set(activity_types))
    score += min(unique_types * 5, 20)  # Max +20 points
    
    return max(0, min(100, score))

if __name__ == "__main__":
    try:
        success = test_itinerary_generation()
        if success:
            print("\n🎉 DIAGNOSTIC TERMINÉ AVEC SUCCÈS")
        else:
            print("\n❌ DIAGNOSTIC ÉCHOUÉ")
    except Exception as e:
        print(f"\n💥 ERREUR CRITIQUE: {e}")
        import traceback
        traceback.print_exc()
