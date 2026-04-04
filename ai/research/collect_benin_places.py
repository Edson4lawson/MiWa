#!/usr/bin/env python3
"""
Script pour collecter et structurer les données des lieux touristiques du Bénin
"""

import json
import uuid
from datetime import datetime

class BeninPlacesCollector:
    def __init__(self):
        self.places = []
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
    
    def create_place(self, name, place_type, city, description, coordinates, price_level=2, **kwargs):
        """Crée un lieu avec toutes les informations nécessaires"""
        place_id = str(uuid.uuid4())[:8]
        
        place = {
            'id': place_id,
            'name': name,
            'slug': name.lower().replace(' ', '-').replace("'", '').replace('é', 'e').replace('è', 'e').replace('ê', 'e'),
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
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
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
                'city': 'Cotonou',
                'coordinates': [6.3512, 2.4278],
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
            },
            {
                'name': 'Boulevard de la Marina',
                'city': 'Cotonou',
                'coordinates': [6.4000, 2.4200],
                'description': 'Promenade maritime avec vue sur le lac',
                'price_level': 1,
                'avg_duration': 60,
                'categories': ['leisure', 'nature'],
                'popularity_score': 4.3
            },
            {
                'name': 'Esplanade de l\'Amazone',
                'city': 'Cotonou',
                'coordinates': [6.3500, 2.4280],
                'description': 'Espace public autour de la statue des Amazones',
                'price_level': 1,
                'avg_duration': 30,
                'categories': ['culture', 'leisure'],
                'popularity_score': 4.5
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
                'name': 'Centre Culturel Artisttik Africa',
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
                'avg_duration': 150,
                'categories': ['beach', 'nature', 'relaxation'],
                'popularity_score': 4.4
            },
            {
                'name': 'Plage de Sèmè',
                'city': 'Sèmè',
                'coordinates': [6.4500, 2.3500],
                'description': 'Plage sauvage préservée',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['beach', 'nature', 'adventure'],
                'popularity_score': 4.3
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
                'description': 'Magnifiques cascades entourées de végétation luxuriante',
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
                'price_level': 2,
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
                'categories': ['nature', 'forest', 'leisure'],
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
    
    def collect_activities(self):
        """Activités touristiques"""
        activities = [
            {
                'name': 'Village lacustre de Ganvié',
                'city': 'Ganvié',
                'coordinates': [6.4678, 2.4167],
                'description': 'La Venise de l\'Afrique, village sur pilotis',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['activity', 'culture', 'nature'],
                'popularity_score': 4.9
            },
            {
                'name': 'Safari dans le Parc National de la Pendjari',
                'city': 'Pendjari',
                'coordinates': [11.7500, 1.7833],
                'description': 'Safari guidé pour observer la faune',
                'price_level': 4,
                'avg_duration': 480,
                'categories': ['activity', 'safari', 'wildlife'],
                'popularity_score': 4.9
            },
            {
                'name': 'Balade en pirogue sur le Lac Nokoué',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4333],
                'description': 'Excursion en pirogue traditionnelle',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['activity', 'culture', 'nature'],
                'popularity_score': 4.7
            },
            {
                'name': 'Randonnée dans les Monts de l\'Atacora',
                'city': 'Natitingou',
                'coordinates': [10.3167, 1.3833],
                'description': 'Randonnée guidée dans les montagnes',
                'price_level': 2,
                'avg_duration': 240,
                'categories': ['activity', 'hiking', 'nature'],
                'popularity_score': 4.5
            }
        ]
        
        for activity in activities:
            place = self.create_place(
                name=activity['name'],
                place_type='activity',
                city=activity['city'],
                description=activity['description'],
                coordinates=activity['coordinates'],
                price_level=activity['price_level'],
                avg_duration=activity['avg_duration'],
                categories=activity['categories'],
                popularity_score=activity['popularity_score'],
                tags=['activity', 'tourism', 'benin']
            )
            self.places.append(place)
    
    def collect_markets(self):
        """Marchés"""
        markets = [
            {
                'name': 'Marché Dantokpa',
                'city': 'Cotonou',
                'coordinates': [6.3708, 2.4361],
                'description': 'Plus grand marché à ciel ouvert d\'Afrique de l\'Ouest',
                'price_level': 1,
                'avg_duration': 180,
                'categories': ['market', 'culture', 'shopping'],
                'popularity_score': 4.7
            },
            {
                'name': 'Marché Ouando',
                'city': 'Porto-Novo',
                'coordinates': [6.4833, 2.6167],
                'description': 'Marché traditionnel de Porto-Novo',
                'price_level': 1,
                'avg_duration': 90,
                'categories': ['market', 'culture', 'shopping'],
                'popularity_score': 4.3
            },
            {
                'name': 'Marché Arzèkè',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4333],
                'description': 'Marché artisanal et d\'art',
                'price_level': 2,
                'avg_duration': 90,
                'categories': ['market', 'craft', 'shopping'],
                'popularity_score': 4.4
            }
        ]
        
        for market in markets:
            place = self.create_place(
                name=market['name'],
                place_type='market',
                city=market['city'],
                description=market['description'],
                coordinates=market['coordinates'],
                price_level=market['price_level'],
                avg_duration=market['avg_duration'],
                categories=market['categories'],
                popularity_score=market['popularity_score'],
                tags=['market', 'shopping', 'culture']
            )
            self.places.append(place)
    
    def collect_restaurants(self):
        """Restaurants"""
        restaurants = [
            {
                'name': 'Bab\'s Dock',
                'city': 'Cotonou',
                'coordinates': [6.3489, 2.3211],
                'description': 'Restaurant et base nautique sur le lac Nokoué',
                'price_level': 3,
                'avg_duration': 240,
                'categories': ['restaurant', 'leisure', 'water'],
                'popularity_score': 4.9
            },
            {
                'name': 'La Cabane du Pêcheur',
                'city': 'Cotonou',
                'coordinates': [6.3950, 2.3950],
                'description': 'Restaurant de fruits de mer',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['restaurant', 'seafood'],
                'popularity_score': 4.6
            },
            {
                'name': 'Le Berlin',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4333],
                'description': 'Restaurant européen raffiné',
                'price_level': 4,
                'avg_duration': 120,
                'categories': ['restaurant', 'fine_dining'],
                'popularity_score': 4.5
            },
            {
                'name': 'Chez Maman Bénin',
                'city': 'Cotonou',
                'coordinates': [6.3800, 2.4200],
                'description': 'Cuisine béninoise authentique',
                'price_level': 2,
                'avg_duration': 90,
                'categories': ['restaurant', 'local_cuisine'],
                'popularity_score': 4.7
            },
            {
                'name': 'Le Garden',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4167],
                'description': 'Restaurant avec jardin',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['restaurant', 'garden'],
                'popularity_score': 4.4
            },
            {
                'name': 'La Marina',
                'city': 'Cotonou',
                'coordinates': [6.4000, 2.4200],
                'description': 'Restaurant avec vue sur la marina',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['restaurant', 'marina'],
                'popularity_score': 4.5
            },
            {
                'name': 'L\'Arcade',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4250],
                'description': 'Restaurant moderne',
                'price_level': 3,
                'avg_duration': 90,
                'categories': ['restaurant', 'modern'],
                'popularity_score': 4.3
            },
            {
                'name': 'Obama Beach Restaurant',
                'city': 'Ouidah',
                'coordinates': [6.3300, 2.1000],
                'description': 'Restaurant sur la plage Obama',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['restaurant', 'beach'],
                'popularity_score': 4.5
            }
        ]
        
        for restaurant in restaurants:
            place = self.create_place(
                name=restaurant['name'],
                place_type='restaurant',
                city=restaurant['city'],
                description=restaurant['description'],
                coordinates=restaurant['coordinates'],
                price_level=restaurant['price_level'],
                avg_duration=restaurant['avg_duration'],
                categories=restaurant['categories'],
                popularity_score=restaurant['popularity_score'],
                tags=['restaurant', 'food', 'benin']
            )
            self.places.append(place)
    
    def collect_bars(self):
        """Bars et nightlife"""
        bars = [
            {
                'name': 'Codebar',
                'city': 'Cotonou',
                'coordinates': [6.3920, 2.3880],
                'description': 'Club de plage avec ambiance',
                'price_level': 3,
                'avg_duration': 180,
                'categories': ['bar', 'nightlife', 'beach'],
                'popularity_score': 4.6
            },
            {
                'name': 'Livingstone',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4333],
                'description': 'Bar lounge branché',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['bar', 'lounge'],
                'popularity_score': 4.4
            },
            {
                'name': 'Blue Lagoon Lounge',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4167],
                'description': 'Bar avec piscine',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['bar', 'pool', 'lounge'],
                'popularity_score': 4.5
            },
            {
                'name': 'Le Privilege',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4250],
                'description': 'Bar exclusif',
                'price_level': 4,
                'avg_duration': 120,
                'categories': ['bar', 'luxury'],
                'popularity_score': 4.3
            },
            {
                'name': 'Club 76',
                'city': 'Cotonou',
                'coordinates': [6.3800, 2.4200],
                'description': 'Club de nuit',
                'price_level': 3,
                'avg_duration': 180,
                'categories': ['bar', 'nightclub'],
                'popularity_score': 4.4
            },
            {
                'name': 'Sky Bar Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4333],
                'description': 'Bar sur le toit avec vue',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['bar', 'rooftop'],
                'popularity_score': 4.5
            },
            {
                'name': 'Black Pearl Lounge',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4167],
                'description': 'Bar lounge élégant',
                'price_level': 3,
                'avg_duration': 120,
                'categories': ['bar', 'lounge'],
                'popularity_score': 4.3
            },
            {
                'name': 'Chill Out Lounge',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4250],
                'description': 'Bar détente',
                'price_level': 2,
                'avg_duration': 90,
                'categories': ['bar', 'lounge'],
                'popularity_score': 4.2
            }
        ]
        
        for bar in bars:
            place = self.create_place(
                name=bar['name'],
                place_type='bar',
                city=bar['city'],
                description=bar['description'],
                coordinates=bar['coordinates'],
                price_level=bar['price_level'],
                avg_duration=bar['avg_duration'],
                categories=bar['categories'],
                popularity_score=bar['popularity_score'],
                tags=['bar', 'nightlife', 'benin']
            )
            self.places.append(place)
    
    def collect_leisure(self):
        """Loisirs et jeux"""
        leisure = [
            {
                'name': 'Game Center Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4167],
                'description': 'Centre de jeux vidéo',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['leisure', 'gaming'],
                'popularity_score': 4.3
            },
            {
                'name': 'Fun Arena',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4333],
                'description': 'Complexe de loisirs',
                'price_level': 2,
                'avg_duration': 180,
                'categories': ['leisure', 'entertainment'],
                'popularity_score': 4.4
            },
            {
                'name': 'Bowling & Arcade',
                'city': 'Cotonou',
                'coordinates': [6.3800, 2.4200],
                'description': 'Bowling et jeux d\'arcade',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['leisure', 'bowling'],
                'popularity_score': 4.3
            },
            {
                'name': 'Laser Game Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.3833, 2.4250],
                'description': 'Laser game en intérieur',
                'price_level': 2,
                'avg_duration': 90,
                'categories': ['leisure', 'laser'],
                'popularity_score': 4.2
            },
            {
                'name': 'Escape Game Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.3667, 2.4167],
                'description': 'Jeux d\'évasion',
                'price_level': 2,
                'avg_duration': 60,
                'categories': ['leisure', 'escape'],
                'popularity_score': 4.4
            },
            {
                'name': 'Paintball Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.4000, 2.4333],
                'description': 'Terrain de paintball',
                'price_level': 2,
                'avg_duration': 120,
                'categories': ['leisure', 'paintball'],
                'popularity_score': 4.3
            },
            {
                'name': 'Karting Cotonou',
                'city': 'Cotonou',
                'coordinates': [6.4167, 2.4500],
                'description': 'Circuit de karting',
                'price_level': 3,
                'avg_duration': 90,
                'categories': ['leisure', 'karting'],
                'popularity_score': 4.5
            }
        ]
        
        for place_item in leisure:
            place = self.create_place(
                name=place_item['name'],
                place_type='leisure',
                city=place_item['city'],
                description=place_item['description'],
                coordinates=place_item['coordinates'],
                price_level=place_item['price_level'],
                avg_duration=place_item['avg_duration'],
                categories=place_item['categories'],
                popularity_score=place_item['popularity_score'],
                tags=['leisure', 'entertainment', 'benin']
            )
            self.places.append(place)
    
    def collect_all_places(self):
        """Collecte tous les lieux"""
        print("🗺️ Collecte des lieux touristiques du Bénin...")
        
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
        
        self.collect_activities()
        print(f"✅ Activités: {len([p for p in self.places if p['type'] == 'activity'])}")
        
        self.collect_markets()
        print(f"✅ Marchés: {len([p for p in self.places if p['type'] == 'market'])}")
        
        self.collect_restaurants()
        print(f"✅ Restaurants: {len([p for p in self.places if p['type'] == 'restaurant'])}")
        
        self.collect_bars()
        print(f"✅ Bars: {len([p for p in self.places if p['type'] == 'bar'])}")
        
        self.collect_leisure()
        print(f"✅ Loisirs: {len([p for p in self.places if p['type'] == 'leisure'])}")
        
        print(f"🎉 Total lieux collectés: {len(self.places)}")
        return self.places
    
    def save_to_json(self, filename='benin_places_complete.json'):
        """Sauvegarde les lieux en JSON"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.places, f, ensure_ascii=False, indent=2)
        print(f"💾 Lieux sauvegardés dans {filename}")
    
    def generate_sql_inserts(self, filename='benin_places_inserts.sql'):
        """Génère les commandes SQL INSERT"""
        sql_statements = []
        
        for place in self.places:
            # Échapper les apostrophes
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
    {place['is_verified']}, 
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
    collector = BeninPlacesCollector()
    places = collector.collect_all_places()
    
    # Sauvegarder en JSON
    collector.save_to_json()
    
    # Générer les commandes SQL
    collector.generate_sql_inserts()
    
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
    
    print(f"   🏙️  Par ville:")
    for city, count in sorted(city_stats.items()):
        print(f"      - {city}: {count}")
