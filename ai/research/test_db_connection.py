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
    print("✅ Database Connection Successful")
    
    with conn.cursor() as cursor:
        # Vérifier si la table places existe
        cursor.execute("SHOW TABLES LIKE 'places'")
        if cursor.fetchone():
            print("✅ Table 'places' exists")
            
            # Compter les lieux
            cursor.execute("SELECT COUNT(*) FROM places")
            count = cursor.fetchone()[0]
            print(f"✅ Total places: {count}")
            
            # Voir la structure
            cursor.execute("DESCRIBE places")
            columns = cursor.fetchall()
            print("✅ Table structure:")
            for col in columns:
                print(f"   - {col[0]} ({col[1]})")
            
            # Voir quelques exemples
            cursor.execute("SELECT * FROM places LIMIT 3")
            places = cursor.fetchall()
            print("✅ Sample places:")
            for place in places:
                print(f"   - {place}")
                
        else:
            print("❌ Table 'places' NOT FOUND")
            
            # Lister toutes les tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print("Available tables:")
            for table in tables:
                print(f"   - {table[0]}")
    
    conn.close()
    
except Exception as e:
    print(f"❌ Error: {e}")
