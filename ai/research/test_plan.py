import requests
import json

# Test de génération d'itinéraire
payload = {
    "budget": 1500,
    "duration": 7,
    "preferences": ["culture", "nature"],
    "travelers": 2,
    "premium": False,
    "intensity": "balanced",
    "mobility": "fixed",
    "surprise_me": False
}

try:
    response = requests.post("http://localhost:8005/api/plan", json=payload)
    result = response.json()
    
    print("🗓️ ANALYSE DE L'ITINÉRAIRE GÉNÉRÉ")
    
    # Analyse des jours
    days = result.get('days', [])
    print(f"📅 Total jours: {len(days)}")
    
    for i, day in enumerate(days, 1):
        activities = day.get('activities', [])
        print(f"\n📍 Jour {i}:")
        print(f"   🎯 Titre: {day.get('title', 'N/A')}")
        print(f"   📊 Coût: {day.get('total_cost', 0)}€")
        print(f"   ⏱️  Durée: {day.get('estimated_time', 0)} min")
        print(f"   🎪 Activités: {len(activities)}")
        
        if activities:
            for j, activity in enumerate(activities, 1):
                print(f"      {j}. {activity.get('title', 'N/A')}")
                print(f"         📍 {activity.get('location', 'N/A')}")
                print(f"         ⏱️  {activity.get('duration', 0)} min")
                print(f"         💰 {activity.get('price', 0)}€")
        else:
            print("      ❌ AUCUNE ACTIVITÉ !")
    
    # Résumé
    total_activities = sum(len(day.get('activities', [])) for day in days)
    days_with_activities = sum(1 for day in days if day.get('activities'))
    days_without_activities = len(days) - days_with_activities
    
    print(f"\n📊 RÉSUMÉ:")
    print(f"   🎪 Total activités: {total_activities}")
    print(f"   📅 Jours avec activités: {days_with_activities}/{len(days)}")
    print(f"   ❌ Jours sans activités: {days_without_activities}/{len(days)}")
    print(f"   📍 Lieux uniques utilisés: {result.get('summary', {}).get('places_used', 0)}")
    
    # Problème identifié
    if days_without_activities > 0:
        print(f"\n🚨 PROBLÈME DÉTECTÉ:")
        print(f"   ❌ {days_without_activities} jours n'ont pas d'activités")
        print(f"   🔍 Cause probable: Pas assez de lieux pour {len(days)} jours")
        print(f"   💡 Solution: Réutiliser des lieux ou augmenter la base de données")

except Exception as e:
    print(f"❌ Erreur: {e}")
