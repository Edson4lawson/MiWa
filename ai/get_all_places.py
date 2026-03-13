import pymysql
import json

db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306
}

try:
    conn = pymysql.connect(**db_config)
    print("✅ Connexion à la base de données réussie")
    
    with conn.cursor(pymysql.cursors.DictCursor) as cursor:
        cursor.execute("""
            SELECT id, name, type, city, gps_lat, gps_lng, 
                   popularity_score, price_level, metadata
            FROM places 
            WHERE is_verified = 1 
            AND deleted_at IS NULL
            ORDER BY city, name
        """)
        
        places = cursor.fetchall()
        
        print(f"\n🗺️ LISTE COMPLÈTE DES {len(places)} LIEUX AU BÉNIN\n")
        
        for i, place in enumerate(places, 1):
            # Parser metadata
            if isinstance(place['metadata'], str):
                try:
                    metadata = json.loads(place['metadata'])
                except:
                    metadata = {}
            else:
                metadata = place['metadata'] or {}
            
            description = metadata.get('description', 'Non spécifiée')
            categories = metadata.get('categories', [])
            duration = metadata.get('avg_duration', 60)
            
            print(f"📍 {i}. {place['name']}")
            print(f"   🏙️  Ville: {place['city']}")
            print(f"   🏛️  Type: {place['type']}")
            print(f"   📍 GPS: {place['gps_lat']}, {place['gps_lng']}")
            print(f"   ⭐ Popularité: {place['popularity_score']}/5")
            print(f"   💰 Niveau prix: {place['price_level']}/4")
            print(f"   ⏱️  Durée: {duration} min")
            print(f"   🏷️  Catégories: {', '.join(categories) if categories else 'Non spécifiées'}")
            print(f"   📝 Description: {description[:100]}{'...' if len(description) > 100 else ''}")
            print(f"   🆔 ID: {place['id']}")
            print("-" * 60)
        
        # Statistiques
        print(f"\n📊 STATISTIQUES")
        print(f"   📍 Total lieux: {len(places)}")
        
        # Par ville
        cities = {}
        for place in places:
            city = place['city']
            cities[city] = cities.get(city, 0) + 1
        
        print(f"   🏙️  Par ville:")
        for city, count in sorted(cities.items()):
            print(f"      - {city}: {count} lieux")
        
        # Par type
        types = {}
        for place in places:
            ptype = place['type']
            types[ptype] = types.get(ptype, 0) + 1
        
        print(f"   🏛️  Par type:")
        for ptype, count in sorted(types.items()):
            print(f"      - {ptype}: {count} lieux")
    
    conn.close()
    
except Exception as e:
    print(f"❌ Erreur: {e}")
