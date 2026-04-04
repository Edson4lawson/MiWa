import pymysql
import json
import os

db_config = {'host': 'localhost', 'user': 'root', 'password': '', 'database': 'miwa'}
conn = pymysql.connect(**db_config)
cursor = conn.cursor()

try:
    with open('c:/laragon/www/MiWa/ai/places.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        accs = data.get('accommodations', [])
        for p in accs:
            metadata = json.dumps({
                'categories': ['hotel'], 
                'description': p['description'], 
                'price_per_night': p['price_per_night'], 
                'comfort_level': p['comfort_level']
            })
            sql = """
            INSERT INTO places (
                id, name, slug, type, category, description, address, city, 
                gps_lat, gps_lng, price_level, popularity_score, safety_score, 
                is_verified, metadata, created_at, updated_at
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
            """
            values = (
                p['id'], 
                p['name'], 
                p['name'].lower().replace(' ', '-'), 
                'hotel', 
                'Hôtels et resorts', 
                p['description'], 
                p['zone'] + ', Bénin', 
                p['zone'], 
                p['coords']['lat'], 
                p['coords']['lng'], 
                3, 
                4.5, 
                5, 
                1, 
                metadata
            )
            cursor.execute(sql, values)
            print(f"Inserted hotel: {p['name']}")
    conn.commit()
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
