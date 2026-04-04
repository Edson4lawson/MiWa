#!/usr/bin/env python3
"""
Script pour ajouter les 7 lieux manquants à la base de données
"""

import pymysql
import json
from datetime import datetime

class MissingPlacesAdder:
    def __init__(self):
        self.db_config = {
            "host": "127.0.0.1",
            "user": "root",
            "password": "",
            "database": "MIWa",
            "port": 3306
        }
    
    def add_missing_places(self):
        """Ajoute les 7 lieux manquants"""
        
        # Les 7 lieux manquants
        missing_places = [
            {
                'name': 'Village lacustre de Ganvié',
                'city': 'Ganvié',
                'coordinates': [6.4678, 2.4167],
                'description': 'La Venise de l\'Afrique, village sur pilotis',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['activity', 'culture', 'nature'],
                'popularity_score': 4.9,
                'type': 'activity'
            },
            {
                'name': 'Safari dans le Parc National de la Pendjari',
                'city': 'Pendjari',
                'coordinates': [11.7500, 1.7833],
                'description': 'Safari guidé pour observer la faune',
                'price_level': 4,
                'avg_duration': 480,
                'categories': ['activity', 'safari', 'wildlife'],
                'popularity_score': 4.9,
                'type': 'activity'
            },
            {
                'name': 'Balade en pirogue sur le Lac Nokoué',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4333],
                'description': 'Excursion en pirogue traditionnelle',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['activity', 'culture', 'nature'],
                'popularity_score': 4.7,
                'type': 'activity'
            },
            {
                'name': 'Randonnée dans les Monts de l\'Atacora',
                'city': 'Natitingou',
                'coordinates': [10.3167, 1.3833],
                'description': 'Randonnée guidée dans les montagnes',
                'price_level': 2,
                'avg_duration': 240,
                'categories': ['activity', 'hiking', 'nature'],
                'popularity_score': 4.5,
                'type': 'activity'
            },
            {
                'name': 'Lac Nokoué',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4333],
                'description': 'Plus grand lac du Bénin avec villages lacustres',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['lake', 'culture', 'nature'],
                'popularity_score': 4.8,
                'type': 'lake'
            },
            {
                'name': 'Lac Ahémé',
                'city': 'Possotomè',
                'coordinates': [6.5833, 2.0167],
                'description': 'Lac avec station thermale',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['lake', 'wellness', 'nature'],
                'popularity_score': 4.5,
                'type': 'lake'
            },
            {
                'name': 'Lagune de Porto-Novo',
                'city': 'Porto-Novo',
                'coordinates': [6.4833, 2.6167],
                'description': 'Lagune historique de la capitale',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['lake', 'nature', 'history'],
                'popularity_score': 4.2,
                'type': 'lake'
            }
        ]
        
        try:
            conn = pymysql.connect(**self.db_config)
            cursor = conn.cursor()
            
            print("🔧 Ajout des 7 lieux manquants...")
            print("=" * 50)
            
            success_count = 0
            error_count = 0
            
            for i, place in enumerate(missing_places, 1):
                try:
                    # Générer un ID unique
                    import uuid
                    place_id = str(uuid.uuid4())[:8]
                    
                    # Générer un slug unique
                    base_slug = place['name'].lower().replace(' ', '-').replace("'", '').replace('é', 'e').replace('è', 'e').replace('ê', 'e')
                    city_suffix = f"-{place['city'].lower().replace(' ', '-')}"
                    unique_slug = f"{base_slug}{city_suffix}"
                    
                    # Préparer les données
                    opening_hours = json.dumps({})
                    metadata = json.dumps({
                        'categories': place['categories'],
                        'description': place['description'],
                        'price_level': place['price_level'],
                        'avg_duration': place['avg_duration'],
                        'special_features': [],
                        'best_time_to_visit': 'Toute l\'année',
                        'accessibility': True,
                        'languages': ['Français', 'Fon'],
                        'tags': place['categories']
                    })
                    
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
                        place_id,
                        place['name'],
                        unique_slug,
                        place['type'],
                        self.get_category_name(place['type']),
                        place['description'],
                        f"{place['city']}, Bénin",
                        place['city'],
                        place['coordinates'][0],
                        place['coordinates'][1],
                        None,  # phone
                        None,  # email
                        None,  # website
                        None,  # cover_image
                        None,  # logo
                        opening_hours,
                        place['price_level'],
                        place['popularity_score'],
                        4.8,  # safety_score
                        'free',  # subscription_plan
                        'active',  # subscription_status
                        1,  # is_verified
                        None,  # owner_id
                        metadata,
                        datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                        datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                        None  # deleted_at
                    )
                    
                    cursor.execute(sql, values)
                    success_count += 1
                    print(f"✅ {i}/7 {place['name']} ajouté avec succès")
                
                except Exception as e:
                    error_count += 1
                    print(f"❌ Erreur lors de l'ajout de {place['name']}: {e}")
            
            # Commit des transactions
            conn.commit()
            
            print(f"\n🎉 Ajout terminé!")
            print(f"   ✅ Succès: {success_count} lieux")
            print(f"   ❌ Erreurs: {error_count} lieux")
            
            # Vérification finale
            cursor.execute("SELECT COUNT(*) FROM places")
            total_count = cursor.fetchone()[0]
            
            print(f"\n📊 Vérification finale:")
            print(f"   📍 Total lieux dans la base: {total_count}")
            
            conn.close()
            
            return total_count
            
        except Exception as e:
            print(f"❌ Erreur générale: {e}")
            return None
    
    def get_category_name(self, place_type):
        """Retourne le nom de la catégorie"""
        categories = {
            'activity': 'Activités touristiques',
            'lake': 'Lacs et lagunes',
            'historical_site': 'Sites historiques et culturels',
            'museum': 'Musées et centres culturels',
            'beach': 'Plages',
            'park': 'Nature, montagnes et paysages',
            'restaurant': 'Restaurants',
            'bar': 'Bars et nightlife',
            'leisure': 'Loisirs et jeux',
            'market': 'Marchés',
            'golf': 'Golf et sport',
            'attraction': 'Parcs et attractions',
            'cinema': 'Cinémas',
            'hotel': 'Hôtels et resorts',
            'resort': 'Stations touristiques'
        }
        return categories.get(place_type, 'Autre')

if __name__ == "__main__":
    adder = MissingPlacesAdder()
    
    print("🚀 Ajout des 7 lieux manquants à la base de données")
    print("=" * 50)
    
    total_count = adder.add_missing_places()
    
    if total_count and total_count >= 76:
        print(f"\n🎉 Mission accomplie! Votre base contient maintenant {total_count} lieux touristiques du Bénin!")
        print("🌟 L'IA pourra maintenant générer des itinéraires avec 100% des lieux!")
    else:
        print(f"\n❌ L'ajout a échoué. Total final: {total_count}")
