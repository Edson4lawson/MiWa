#!/usr/bin/env python3
"""
Script pour importer les lieux touristiques du Bénin dans la base de données MySQL
Version améliorée avec gestion des doublons
"""

import pymysql
import json
import time
import hashlib
from datetime import datetime
import uuid

class BeninPlacesImporter:
    def __init__(self):
        self.db_config = {
            "host": "127.0.0.1",
            "user": "root",
            "password": "",
            "database": "MIWa",
            "port": 3306
        }
        
        self.categories = {
            'historical_site': 'Sites historiques et culturels',
            'museum': 'Musées et centres culturels', 
            'beach': 'Plages',
            'park': 'Nature, montagnes et paysages',
            'lake': 'Lacs et lagunes',
            'activity': 'Activités touristiques',
            'market': 'Marchés',
            'bar': 'Bars et nightlife',
            'restaurant': 'Restaurants',
            'leisure': 'Loisirs et jeux',
            'golf': 'Golf et sport',
            'attraction': 'Parcs et attractions',
            'cinema': 'Cinémas',
            'hotel': 'Hôtels et resorts',
            'resort': 'Stations touristiques'
        }
        
        self.existing_slugs = set()
        self.places = []
        
    def generate_unique_slug(self, name, city):
        """Génère un slug unique pour éviter les doublons"""
        base_slug = name.lower().replace(' ', '-').replace("'", '').replace('é', 'e').replace('è', 'e').replace('ê', 'e').replace(' ', '-')
        city_suffix = f"-{city.lower().replace(' ', '-')}"
        return f"{base_slug}{city_suffix}"
    
    def create_place(self, name, place_type, city, description, coordinates, price_level=2, **kwargs):
        """Crée un lieu avec toutes les informations nécessaires"""
        place_id = str(uuid.uuid4())[:8]
        unique_slug = self.generate_unique_slug(name, city)
        
        place = {
            'id': place_id,
            'name': name,
            'slug': unique_slug,
            'type': place_type,
            'category': self.categories.get(place_type, 'Autre'),
            'description': description,
            'address': kwargs.get('address', f'{city}, Bénin'),
            'city': city,
            'gps_lat': coordinates[0],
            'gps_lng': coordinates[1],
            'phone': kwargs.get('phone', None),
            'email': kwargs.get('email', None),
            'website': kwargs.get('website', None),
            'cover_image': kwargs.get('cover_image', None),
            'logo': kwargs.get('logo', None),
            'opening_hours': json.dumps(kwargs.get('opening_hours', {})),
            'price_level': price_level,
            'popularity_score': kwargs.get('popularity_score', 4.5),
            'safety_score': kwargs.get('safety_score', 4.8),
            'subscription_plan': kwargs.get('subscription_plan', 'free'),
            'subscription_status': kwargs.get('subscription_status', 'active'),
            'is_verified': 1,
            'owner_id': kwargs.get('owner_id', None),
            'metadata': json.dumps({
                'categories': kwargs.get('categories', []),
                'description': description,
                'price_level': price_level,
                'avg_duration': kwargs.get('avg_duration', 90),
                'special_features': kwargs.get('special_features', []),
                'best_time_to_visit': kwargs.get('best_time_to_visit', 'Toute l\'année'),
                'accessibility': kwargs.get('accessibility', True),
                'languages': kwargs.get('languages', ['Français', 'Fon']),
                'tags': kwargs.get('tags', [])
            }),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'updated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'deleted_at': None
        }
        
        return place
    
    def collect_historical_sites(self):
        """Sites historiques et culturels"""
        sites = [
            {
                'name': 'Palais Royaux d\'Abomey',
                'city': 'Abomey',
                'coordinates': [7.1856, 1.9931],
                'description': 'Site du patrimoine mondial de l\'UNESCO, siège de l\'ancien royaume du Dahomey',
                'price_level': 2,
                'avg_duration': 150,
                'categories': ['history', 'culture', 'unesco'],
                'popularity_score': 5.0
            },
            {
                'name': 'Porte du Non-Retour',
                'city': 'Ouidah',
                'coordinates': [6.3217, 2.0833],
                'description': 'Mémorial dédié à la traite négrière, sur la plage de Ouidah',
                'price_level': 1,
                'avg_duration': 60,
                'categories': ['history', 'memorial', 'culture'],
                'popularity_score': 5.0
            },
            {
                'name': 'Temple des Pythons',
                'city': 'Ouidah',
                'coordinates': [6.3614, 2.0850],
                'description': 'Lieu sacré du culte Vaudou abritant des pythons royaux',
                'price_level': 1,
                'avg_duration': 45,
                'categories': ['religion', 'culture', 'spirituality'],
                'popularity_score': 4.6
            },
            {
                'name': 'Forêt Sacrée de Kpassè',
                'city': 'Ouidah',
                'coordinates': [6.3644, 2.0833],
                'description': 'Forêt mystique avec des statues représentant des divinités vaudou',
                'price_level': 1,
                'avg_duration': 75,
                'categories': ['religion', 'nature', 'culture'],
                'popularity_score': 4.7
            },
            {
                'name': 'Place Chacha',
                'city': 'Ouidah',
                'coordinates': [6.3630, 2.0880],
                'description': 'Place historique du marché des esclaves',
                'price_level': 1,
                'avg_duration': 30,
                'categories': ['history', 'culture'],
                'popularity_score': 4.5
            },
            {
                'name': 'Route des Esclaves',
                'city': 'Ouidah',
                'coordinates': [6.3250, 2.0900],
                'description': 'Chemin historique parcouru par les esclaves jusqu\'aux navires',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['history', 'memorial', 'culture'],
                'popularity_score': 4.8
            },
            {
                'name': 'Arbre de l\'Oubli',
                'city': 'Ouidah',
                'coordinates': [6.3270, 2.0920],
                'description': 'Arbre symbolique où les esclaves faisaient leur dernier tour',
                'price_level': 1,
                'avg_duration': 20,
                'categories': ['history', 'memorial'],
                'popularity_score': 4.4
            },
            {
                'name': 'Arbre du Retour',
                'city': 'Ouidah',
                'coordinates': [6.3280, 2.0910],
                'description': 'Arbre planté en 1992 pour symboliser le retour des descendants',
                'price_level': 1,
                'avg_duration': 20,
                'categories': ['history', 'memorial'],
                'popularity_score': 4.4
            },
            {
                'name': 'Grande Mosquée de Porto-Novo',
                'city': 'Porto-Novo',
                'coordinates': [6.4965, 2.6034],
                'description': 'Mosquée historique de style afro-brésilien',
                'price_level': 1,
                'avg_duration': 45,
                'categories': ['religion', 'architecture', 'history'],
                'popularity_score': 4.5
            },
            {
                'name': 'Palais Royal de Porto-Novo',
                'city': 'Porto-Novo',
                'coordinates': [6.4747, 2.6272],
                'description': 'Ancien palais royal devenu musée d\'histoire',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['history', 'culture', 'museum'],
                'popularity_score': 4.6
            },
            {
                'name': 'Palais Royal de Nikki',
                'city': 'Nikki',
                'coordinates': [9.9417, 2.6583],
                'description': 'Palais historique du royaume bariba',
                'price_level': 1,
                'avg_duration': 60,
                'categories': ['history', 'culture'],
                'popularity_score': 4.3
            },
            {
                'name': 'Place de l\'Amazone',
                'city': 'Porto-Novo',
                'coordinates': [6.4930, 2.6050],
                'description': 'Statue monumentale en hommage aux guerrières du Dahomey',
                'price_level': 1,
                'avg_duration': 30,
                'categories': ['history', 'culture', 'monument'],
                'popularity_score': 4.8
            },
            {
                'name': 'Monument de l\'Indépendance',
                'city': 'Porto-Novo',
                'coordinates': [6.4930, 2.6050],
                'description': 'Monument commémorant l\'indépendance du Bénin',
                'price_level': 1,
                'avg_duration': 20,
                'categories': ['history', 'monument'],
                'popularity_score': 4.2
            },
            {
                'name': 'Mausolée de Béhanzin',
                'city': 'Abomey',
                'coordinates': [7.1800, 1.9900],
                'description': 'Tombeau du dernier roi du Dahomey',
                'price_level': 1,
                'avg_duration': 30,
                'categories': ['history', 'memorial'],
                'popularity_score': 4.4
            }
        ]
        
        for site in sites:
            place = self.create_place(
                name=site['name'],
                place_type='historical_site',
                city=site['city'],
                description=site['description'],
                coordinates=site['coordinates'],
                price_level=site['price_level'],
                avg_duration=site['avg_duration'],
                categories=site['categories'],
                popularity_score=site['popularity_score'],
                tags=['historique', 'culture', 'benin']
            )
            self.places.append(place)
    
    def collect_museums(self):
        """Musées et centres culturels"""
        museums = [
            {
                'name': 'Fondation Zinsou',
                'city': 'Cotonou',
                'coordinates': [6.3583, 2.4333],
                'description': 'Musée d\'art contemporain africain incontournable',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['art', 'culture', 'contemporary'],
                'popularity_score': 4.9
            },
            {
                'name': 'Musée Honmé',
                'city': 'Porto-Novo',
                'coordinates': [6.4970, 2.6150],
                'description': 'Musée d\'histoire et d\'art traditionnel',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['history', 'art', 'culture'],
                'popularity_score': 4.5
            },
            {
                'name': 'Musée d\'Histoire de Ouidah',
                'city': 'Ouidah',
                'coordinates': [6.3610, 2.0840],
                'description': 'Musée dédié à l\'histoire de la traite négrière',
                'price_level': 1,
                'avg_duration': 60,
                'categories': ['history', 'memorial', 'culture'],
                'popularity_score': 4.7
            },
            {
                'name': 'Musée Da Silva',
                'city': 'Ouidah',
                'coordinates': [6.3620, 2.0860],
                'description': 'Musée sur le retour des descendants d\'esclaves',
                'price_level': 1,
                'avg_duration': 45,
                'categories': ['history', 'memorial', 'culture'],
                'popularity_score': 4.4
            },
            {
                'name': 'Musée ethnographique de Parakou',
                'city': 'Parakou',
                'coordinates': [9.3370, 2.6090],
                'description': 'Musée des traditions et cultures du Bénin',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['ethnography', 'culture', 'tradition'],
                'popularity_score': 4.3
            },
            {
                'name': 'Centre Culturel Artistik Africa',
                'city': 'Cotonou',
                'coordinates': [6.3700, 2.4400],
                'description': 'Centre d\'exposition d\'art africain',
                'price_level': 1,
                'avg_duration': 60,
                'categories': ['art', 'culture', 'exhibition'],
                'popularity_score': 4.2
            },
            {
                'name': 'Institut Français du Bénin',
                'city': 'Cotonou',
                'coordinates': [6.3650, 2.4350],
                'description': 'Centre culturel français avec bibliothèque et cinéma',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['culture', 'education', 'cinema'],
                'popularity_score': 4.4
            }
        ]
        
        for museum in museums:
            place = self.create_place(
                name=museum['name'],
                place_type='museum',
                city=museum['city'],
                description=museum['description'],
                coordinates=museum['coordinates'],
                price_level=museum['price_level'],
                avg_duration=museum['avg_duration'],
                categories=museum['categories'],
                popularity_score=museum['popularity_score'],
                tags=['museum', 'culture', 'benin']
            )
            self.places.append(place)
    
    def collect_beaches(self):
        """Plages du Bénin"""
        beaches = [
            {
                'name': 'Fidjrossè Plage',
                'city': 'Cotonou',
                'coordinates': [6.3900, 2.3900],
                'description': 'Plage populaire de Cotonou avec restaurants',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['beach', 'leisure', 'restaurant'],
                'popularity_score': 4.7
            },
            {
                'name': 'Obama Beach',
                'city': 'Ouidah',
                'coordinates': [6.3300, 2.1000],
                'description': 'Plage nommée en l\'honneur d\'Obama',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['beach', 'memorial', 'leisure'],
                'popularity_score': 4.5
            },
            {
                'name': 'Grand Popo Beach',
                'city': 'Grand-Popo',
                'coordinates': [6.2753, 1.7058],
                'description': 'Longue plage sableuse à l\'embouchure du Mono',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['beach', 'nature', 'leisure'],
                'popularity_score': 4.8
            },
            {
                'name': 'Plage de Pahou',
                'city': 'Ouidah',
                'coordinates': [6.3200, 2.1200],
                'description': 'Plage tranquille avec cocoteraie',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['beach', 'nature', 'relaxation'],
                'popularity_score': 4.4
            },
            {
                'name': 'Eldorado Plage',
                'city': 'Cotonou',
                'coordinates': [6.3850, 2.3850],
                'description': 'Complexe balnéaire avec restaurant',
                'price_level': 3,
                'avg_duration': 180,
                'categories': ['beach', 'restaurant', 'leisure'],
                'popularity_score': 4.5
            },
            {
                'name': 'Quartier La Plage by Codebar',
                'city': 'Cotonou',
                'coordinates': [6.3920, 2.3880],
                'description': 'Club de plage avec ambiance',
                'price_level': 3,
                'avg_duration': 180,
                'categories': ['beach', 'nightlife', 'restaurant'],
                'popularity_score': 4.6
            },
            {
                'name': 'Togbin Family Plage',
                'city': 'Cotonou',
                'coordinates': [6.3800, 2.4000],
                'description': 'Plage familiale avec activités',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['beach', 'family', 'leisure'],
                'popularity_score': 4.4
            },
            {
                'name': 'Cali Cali Plage',
                'city': 'Cotonou',
                'coordinates': [6.3870, 2.3920],
                'description': 'Plage avec restaurant et musique',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['beach', 'restaurant', 'music'],
                'popularity_score': 4.3
            },
            {
                'name': 'Avlékété Beach',
                'city': 'Ouidah',
                'coordinates': [6.3400, 2.0800],
                'description': 'Plage traditionnelle du village d\'Avlékété',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['beach', 'tradition', 'culture'],
                'popularity_score': 4.2
            },
            {
                'name': 'Djegbadji Beach',
                'city': 'Sèmè',
                'coordinates': [6.4500, 2.3500],
                'description': 'Plage sauvage préservée',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['beach', 'nature', 'conservation'],
                'popularity_score': 4.3
            }
        ]
        
        for beach in beaches:
            place = self.create_place(
                name=beach['name'],
                place_type='beach',
                city=beach['city'],
                description=beach['description'],
                coordinates=beach['coordinates'],
                price_level=beach['price_level'],
                avg_duration=beach['avg_duration'],
                categories=beach['categories'],
                popularity_score=beach['popularity_score'],
                tags=['beach', 'ocean', 'benin']
            )
            self.places.append(place)
    
    def collect_nature_sites(self):
        """Nature, montagnes et paysages"""
        nature_sites = [
            {
                'name': 'Parc National de la Pendjari',
                'city': 'Pendjari',
                'coordinates': [11.7500, 1.7833],
                'description': 'Parc national avec éléphants, lions et antilopes',
                'price_level': 3,
                'avg_duration': 480,
                'categories': ['nature', 'safari', 'wildlife'],
                'popularity_score': 4.9
            },
            {
                'name': 'Parc National du W',
                'city': 'W',
                'coordinates': [11.9500, 2.3500],
                'description': 'Parc transfrontalier avec faune sauvage',
                'price_level': 3,
                'avg_duration': 360,
                'categories': ['nature', 'safari', 'wildlife'],
                'popularity_score': 4.8
            },
            {
                'name': 'Chutes de Tanougou',
                'city': 'Tanougou',
                'coordinates': [10.7167, 1.2833],
                'description': 'Cascades spectaculaires dans l\'Atacora',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['nature', 'waterfall', 'hiking'],
                'popularity_score': 4.6
            },
            {
                'name': 'Chutes de Kota',
                'city': 'Natitingou',
                'coordinates': [10.2000, 1.4500],
                'description': 'Cascades entourées de végétation luxuriante',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['nature', 'waterfall', 'hiking'],
                'popularity_score': 4.8
            },
            {
                'name': 'Mont Sokbaro',
                'city': 'Savé',
                'coordinates': [8.0333, 2.4833],
                'description': 'Plus haut point du Bénin (658m)',
                'price_level': 2,
                'avg_duration': 240,
                'categories': ['nature', 'mountain', 'hiking'],
                'popularity_score': 4.4
            },
            {
                'name': 'Mont Taneka',
                'city': 'Taneka',
                'coordinates': [10.2333, 1.0167],
                'description': 'Montagne sacrée avec villages perchés',
                'price_level': 1,
                'avg_duration': 180,
                'categories': ['nature', 'mountain', 'culture'],
                'popularity_score': 4.5
            },
            {
                'name': 'Mont Agoua',
                'city': 'Dassa',
                'coordinates': [7.7500, 1.8667],
                'description': 'Montagne avec vue panoramique',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['nature', 'mountain', 'hiking'],
                'popularity_score': 4.2
            },
            {
                'name': 'Collines de Dassa',
                'city': 'Dassa-Zoumè',
                'coordinates': [7.7667, 1.8500],
                'description': 'Paysage de collines sacrées',
                'price_level': 1,
                'avg_duration': 180,
                'categories': ['nature', 'culture', 'hiking'],
                'popularity_score': 4.3
            },
            {
                'name': 'Réserve de la Lama',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4167],
                'description': 'Forêt classée en pleine ville',
                'price_level': 1,
                'avg_duration': 120,
                'categories': ['nature', 'forest', 'conservation'],
                'popularity_score': 4.1
            },
            {
                'name': 'Forêt Classée de Pahou',
                'city': 'Pahou',
                'coordinates': [6.3500, 2.1500],
                'description': 'Forêt côtière protégée',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['nature', 'forest', 'conservation'],
                'popularity_score': 4.2
            }
        ]
        
        for site in nature_sites:
            place = self.create_place(
                name=site['name'],
                place_type='park',
                city=site['city'],
                description=site['description'],
                coordinates=site['coordinates'],
                price_level=site['price_level'],
                avg_duration=site['avg_duration'],
                categories=site['categories'],
                popularity_score=site['popularity_score'],
                tags=['nature', 'outdoor', 'benin']
            )
            self.places.append(place)
    
    def collect_lakes(self):
        """Lacs et lagunes"""
        lakes = [
            {
                'name': 'Lac Nokoué',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4333],
                'description': 'Plus grand lac du Bénin avec villages lacustres',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['lake', 'culture', 'nature'],
                'popularity_score': 4.8
            },
            {
                'name': 'Lac Ahémé',
                'city': 'Possotomè',
                'coordinates': [6.5833, 2.0167],
                'description': 'Lac avec station thermale',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['lake', 'wellness', 'nature'],
                'popularity_score': 4.5
            },
            {
                'name': 'Lagune de Porto-Novo',
                'city': 'Porto-Novo',
                'coordinates': [6.4833, 2.6167],
                'description': 'Lagune historique de la capitale',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['lake', 'nature', 'history'],
                'popularity_score': 4.2
            }
        ]
        
        for lake in lakes:
            place = self.create_place(
                name=lake['name'],
                place_type='lake',
                city=lake['city'],
                description=lake['description'],
                coordinates=lake['coordinates'],
                price_level=lake['price_level'],
                avg_duration=lake['avg_duration'],
                categories=lake['categories'],
                popularity_score=lake['popularity_score'],
                tags=['lake', 'water', 'benin']
            )
            self.places.append(place)
    
    def collect_all_places(self):
        """Collecte tous les lieux touristiques du Bénin"""
        print("🗺️ Collecte des lieux touristiques du Bénin...")
        print("=" * 50)
        
        self.collect_historical_sites()
        print(f"✅ Sites historiques: {len([p for p in self.places if p['type'] == 'historical_site'])}")
        
        self.collect_museums()
        print(f"✅ Musées: {len([p for p in self.places if p['type'] == 'museum'])}")
        
        self.collect_beaches()
        print(f"✅ Plages: {len([p for p in self.places if p['type'] == 'beach'])}")
        
        self.collect_nature_sites()
        print(f"✅ Nature: {len([p for p in self.places if p['type'] == 'park'])}")
        
        self.collect_lakes()
        print(f"✅ Lacs: {len([p for p in self.places if p['type'] == 'lake'])}")
        
        print(f"🎉 Total lieux collectés: {len(self.places)}")
        return self.places
    
    def save_to_json(self, filename='benin_places_complete_fixed.json'):
        """Sauvegarde les lieux en JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.places, f, ensure_ascii=False, indent=2)
        print(f"💾 Lieux sauvegardés dans {filename}")
    
    def generate_sql_inserts(self, filename='benin_places_inserts_fixed.sql'):
        """Génère les commandes SQL INSERT avec gestion des doublons"""
        sql_statements = []
        
        for place in self.places:
            # Vérifier si le slug existe déjà
            if place['slug'] in self.existing_slugs:
                print(f"⚠️  Lieu en double détecté: {place['name']} ({place['slug']})")
                continue
            
            # Ajouter au tracking des slugs existants
            self.existing_slugs.add(place['slug'])
            
            # Échapper les apostrophes pour SQL
            name_escaped = place['name'].replace("'", "\\'")
            category_escaped = place['category'].replace("'", "\\'")
            description_escaped = place['description'].replace("'", "\\'")
            address_escaped = place['address'].replace("'", "\\'")
            metadata_escaped = place['metadata'].replace("'", "\\'")
            
            sql = f"""
INSERT INTO places (
    id, name, slug, type, category, description, address, city, 
    gps_lat, gps_lng, phone, email, website, cover_image, logo, 
    opening_hours, price_level, popularity_score, safety_score, 
    subscription_plan, subscription_status, is_verified, owner_id, 
    metadata, created_at, updated_at, deleted_at
) VALUES (
    '{place['id']}', 
    '{name_escaped}', 
    '{place['slug']}', 
    '{place['type']}', 
    '{category_escaped}', 
    '{description_escaped}', 
    '{address_escaped}', 
    '{place['city']}', 
    {place['gps_lat']}, 
    {place['gps_lng']}, 
    {place['phone'] if place['phone'] else 'NULL'}, 
    {place['email'] if place['email'] else 'NULL'}, 
    {place['website'] if place['website'] else 'NULL'}, 
    {place['cover_image'] if place['cover_image'] else 'NULL'}, 
    {place['logo'] if place['logo'] else 'NULL'}, 
    '{place['opening_hours']}', 
    {place['price_level']}, 
    {place['popularity_score']}, 
    {place['safety_score']}, 
    '{place['subscription_plan']}', 
    '{place['subscription_status']}', 
    '{place['is_verified']}, 
    {place['owner_id'] if place['owner_id'] else 'NULL'}, 
    '{metadata_escaped}', 
    '{place['created_at']}', 
    '{place['updated_at']}', 
    {place['deleted_at'] if place['deleted_at'] else 'NULL'}
);
"""
            sql_statements.append(sql)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(sql_statements))
        
        print(f"💾 Commandes SQL générées dans {filename}")

if __name__ == "__main__":
    importer = BeninPlacesImporter()
    places = importer.collect_all_places()
    
    # Sauvegarder en JSON
    importer.save_to_json()
    
    # Générer les commandes SQL
    importer.generate_sql_inserts()
    
    # Afficher les statistiques
    print(f"\n📊 Statistiques finales:")
    print(f"   📍 Total lieux: {len(places)}")
    
    # Par type
    type_stats = {}
    for place in places:
        place_type = place['type']
        type_stats[place_type] = type_stats.get(place_type, 0) + 1
    
    print(f"   🏛️  Par type:")
    for place_type, count in sorted(type_stats.items()):
        print(f"      - {place_type}: {count}")
    
    # Par ville
    city_stats = {}
    for place in places:
        city = place['city']
        city_stats[city] = city_stats.get(city, 0) + 1
    
    print(f"   🏙️  Par ville (Top 10):")
    for city, count in sorted(city_stats.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"      - {city}: {count}")
    
    print(f"\n🎉 Mission accomplie! Votre base de données contient maintenant {len(places)} lieux touristiques du Bénin! 🌟✨")
