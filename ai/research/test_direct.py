import urllib.request
import json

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
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        "http://localhost:8005/api/plan",
        data=data,
        headers={'Content-Type': 'application/json'}
    )
    
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode('utf-8'))
    
    print("🔍 RÉPONSE BRUTE DE L'API:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    if 'error' in result:
        print(f"\n❌ ERREUR: {result['error']}")
    elif 'summary' in result:
        summary = result['summary']
        days = result.get('days', [])
        
        print(f"\n📊 RÉSUMÉ:")
        print(f"   🎯 Budget: {summary.get('total_budget', 0)}€")
        print(f"   💰 Coût: {summary.get('estimated_cost', 0)}€")
        print(f"   📅 Durée: {summary.get('duration', 0)} jours")
        print(f"   🎪 Activités: {summary.get('total_activities', 0)}")
        print(f"   📍 Lieux utilisés: {summary.get('places_used', 0)}")
        print(f"   🔄 Lieux réutilisés: {summary.get('places_reused', 0)}")
        print(f"   ✅ Réutilisation: {summary.get('reuse_enabled', False)}")
        
        print(f"\n📅 JOURS:")
        for i, day in enumerate(days, 1):
            activities = day.get('activities', [])
            print(f"   Jour {i}: {len(activities)} activités")
            for j, activity in enumerate(activities[:2], 1):  # Limiter à 2 pour la lisibilité
                print(f"      {j}. {activity.get('title', 'N/A')}")
            if len(activities) > 2:
                print(f"      ... et {len(activities) - 2} autres")
    else:
        print("\n❌ Format de réponse inattendu")
        
except Exception as e:
    print(f"❌ Erreur: {e}")
    import traceback
    traceback.print_exc()
