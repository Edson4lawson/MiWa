#!/usr/bin/env python3
"""
Script pour importer les lieux touristiques du Bénin dans la base de données MySQL
"""

import pymysql
import json
import time

class BeninPlacesImporter:
    def __init__(self):
        self.db_config = {
            "host": "127.0.0.1",
            "user": "root",
            "password": "",
            "database": "MIWa",
            "port": 3306
        }
        
    def connect_to_db(self):
        """Connexion à la base de données"""
        try:
            conn = pymysql.connect(**self.db_config)
            print("✅ Connexion à la base de données réussie")
            return conn
        except Exception as e:
            print(f"❌ Erreur de connexion: {e}")
            return None
    
    def clear_existing_data(self, conn):
        """Supprime les données existantes (optionnel)"""
        cursor = conn.cursor()
        
        # Demander confirmation
        print("\n⚠️  ATTENTION: Cette action va supprimer tous les lieux existants!")
        response = input("Voulez-vous continuer? (y/n): ")
        
        if response.lower() == 'y':
            try:
                cursor.execute("DELETE FROM places")
                conn.commit()
                print("✅ Données existantes supprimées")
            except Exception as e:
                print(f"❌ Erreur lors de la suppression: {e}")
                return False
        else:
            print("📋 Conservation des données existantes")
        
        return True
    
    def import_from_json(self, conn, json_file='benin_places_complete.json'):
        """Importe les lieux depuis un fichier JSON"""
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                places = json.load(f)
            
            print(f"📁 Chargement de {len(places)} lieux depuis {json_file}")
            
            cursor = conn.cursor()
            success_count = 0
            error_count = 0
            
            for i, place in enumerate(places, 1):
                try:
                    # Préparer les données
                    opening_hours = json.dumps(place.get('opening_hours', {})) if isinstance(place.get('opening_hours'), dict) else place.get('opening_hours', '{}')
                    metadata = json.dumps(place.get('metadata', {})) if isinstance(place.get('metadata'), dict) else place.get('metadata', '{}')
                    
                    # Insertion
                    sql = """
                    INSERT INTO places (
                        id, name, slug, type, category, description, address, city, 
                        gps_lat, gps_lng, phone, email, website, cover_image, logo, 
                        opening_hours, price_level, popularity_score, safety_score, 
                        subscription_plan, subscription_status, is_verified, owner_id, 
                        metadata, created_at, updated_at, deleted_at
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """
                    
                    values = (
                        place['id'],
                        place['name'],
                        place['slug'],
                        place['type'],
                        place['category'],
                        place['description'],
                        place['address'],
                        place['city'],
                        place['gps_lat'],
                        place['gps_lng'],
                        place.get('phone'),
                        place.get('email'),
                        place.get('website'),
                        place.get('cover_image'),
                        place.get('logo'),
                        opening_hours,
                        place['price_level'],
                        place['popularity_score'],
                        place['safety_score'],
                        place['subscription_plan'],
                        place['subscription_status'],
                        place['is_verified'],
                        place.get('owner_id'),
                        metadata,
                        place['created_at'],
                        place['updated_at'],
                        place.get('deleted_at')
                    )
                    
                    cursor.execute(sql, values)
                    success_count += 1
                    
                    # Progression
                    if i % 10 == 0 or i == len(places):
                        print(f"   📊 Progression: {i}/{len(places)} ({int(i/len(places)*100)}%)")
                
                except Exception as e:
                    print(f"❌ Erreur lors de l'insertion de {place['name']}: {e}")
                    error_count += 1
            
            # Commit des transactions
            conn.commit()
            
            print(f"\n🎉 Import terminé!")
            print(f"   ✅ Succès: {success_count} lieux")
            print(f"   ❌ Erreurs: {error_count} lieux")
            
            return success_count, error_count
            
        except Exception as e:
            print(f"❌ Erreur lors de l'import: {e}")
            return 0, 0
    
    def import_from_sql(self, conn, sql_file='benin_places_inserts.sql'):
        """Importe les lieux depuis un fichier SQL"""
        try:
            with open(sql_file, 'r', encoding='utf-8') as f:
                sql_content = f.read()
            
            # Séparer les commandes SQL
            sql_statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
            
            print(f"📁 Chargement de {len(sql_statements)} commandes SQL depuis {sql_file}")
            
            cursor = conn.cursor()
            success_count = 0
            error_count = 0
            
            for i, sql in enumerate(sql_statements, 1):
                try:
                    cursor.execute(sql)
                    success_count += 1
                    
                    # Progression
                    if i % 10 == 0 or i == len(sql_statements):
                        print(f"   📊 Progression: {i}/{len(sql_statements)} ({int(i/len(sql_statements)*100)}%)")
                
                except Exception as e:
                    print(f"❌ Erreur SQL {i}: {e}")
                    error_count += 1
            
            # Commit des transactions
            conn.commit()
            
            print(f"\n🎉 Import SQL terminé!")
            print(f"   ✅ Succès: {success_count} commandes")
            print(f"   ❌ Erreurs: {error_count} commandes")
            
            return success_count, error_count
            
        except Exception as e:
            print(f"❌ Erreur lors de l'import SQL: {e}")
            return 0, 0
    
    def verify_import(self, conn):
        """Vérifie l'import"""
        cursor = conn.cursor()
        
        try:
            # Compter les lieux
            cursor.execute("SELECT COUNT(*) FROM places")
            total_count = cursor.fetchone()[0]
            
            # Par type
            cursor.execute("SELECT type, COUNT(*) FROM places GROUP BY type ORDER BY COUNT(*) DESC")
            type_stats = cursor.fetchall()
            
            # Par ville
            cursor.execute("SELECT city, COUNT(*) FROM places GROUP BY city ORDER BY COUNT(*) DESC")
            city_stats = cursor.fetchall()
            
            print(f"\n📊 Vérification de l'import:")
            print(f"   📍 Total lieux dans la base: {total_count}")
            
            print(f"   🏛️  Par type:")
            for place_type, count in type_stats:
                print(f"      - {place_type}: {count}")
            
            print(f"   🏙️  Par ville (Top 10):")
            for city, count in city_stats[:10]:
                print(f"      - {city}: {count}")
            
            # Quelques exemples
            cursor.execute("SELECT name, city, type FROM places LIMIT 5")
            examples = cursor.fetchall()
            
            print(f"   🎪 Exemples:")
            for name, city, place_type in examples:
                print(f"      - {name} ({city}) - {place_type}")
            
            return total_count
            
        except Exception as e:
            print(f"❌ Erreur lors de la vérification: {e}")
            return 0
    
    def run_import(self, method='json', clear_data=False):
        """Lance l'import complet"""
        print("🚀 Import des lieux touristiques du Bénin")
        print("=" * 50)
        
        # Connexion
        conn = self.connect_to_db()
        if not conn:
            return
        
        try:
            # Nettoyage optionnel
            if clear_data:
                if not self.clear_existing_data(conn):
                    conn.close()
                    return
            
            # Import
            start_time = time.time()
            
            if method == 'json':
                success, errors = self.import_from_json(conn)
            elif method == 'sql':
                success, errors = self.import_from_sql(conn)
            else:
                print("❌ Méthode non valide. Utilisez 'json' ou 'sql'")
                conn.close()
                return
            
            end_time = time.time()
            
            # Vérification
            total_count = self.verify_import(conn)
            
            print(f"\n⏱️  Durée totale: {end_time - start_time:.2f} secondes")
            
            if total_count > 0:
                print(f"\n🎉 Import réussi! Votre base contient maintenant {total_count} lieux touristiques.")
                print(f"🌟 Votre IA peut maintenant générer des itinéraires avec une grande diversité!")
            else:
                print(f"\n❌ L'import a échoué.")
            
        finally:
            conn.close()
            print("🔌 Connexion fermée")

if __name__ == "__main__":
    importer = BeninPlacesImporter()
    
    print("Choisissez la méthode d'import:")
    print("1. Import depuis JSON (recommandé)")
    print("2. Import depuis SQL")
    print("3. Import depuis JSON avec nettoyage des données existantes")
    
    choice = input("Votre choix (1/2/3): ").strip()
    
    if choice == '1':
        importer.run_import(method='json', clear_data=False)
    elif choice == '2':
        importer.run_import(method='sql', clear_data=False)
    elif choice == '3':
        importer.run_import(method='json', clear_data=True)
    else:
        print("❌ Choix non valide")
