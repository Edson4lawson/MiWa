#!/usr/bin/env python3
"""
Script pour vérifier les lieux actuellement dans la base de données
"""

import pymysql
import json

def check_current_places():
    """Vérifie les lieux actuellement dans la base"""
    try:
        # Connexion à la base
        conn = pymysql.connect(
            host='127.0.0.1',
            user='root',
            password='',
            database='MIWa',
            port=3306
        )
        cursor = conn.cursor()
        
        # Récupérer tous les lieux actuels
        cursor.execute('SELECT name, city, type FROM places ORDER BY city, name')
        current_places = cursor.fetchall()
        
        print('📊 LIEUX ACTUELLEMENT DANS VOTRE BASE DE DONNÉES:')
        print('=' * 60)
        
        # Par ville
        city_stats = {}
        for place in current_places:
            name, city, place_type = place
            if city not in city_stats:
                city_stats[city] = []
            city_stats[city].append({'name': name, 'type': place_type})
        
        for city, places in sorted(city_stats.items()):
            print(f'\n🏙️ {city} ({len(places)} lieux):')
            for place in places[:5]:  # Limiter à 5 par ville pour la lisibilité
                print(f'   • {place["name"]} ({place["type"]})')
            if len(places) > 5:
                print(f'   • ... et {len(places) - 5} autres')
        
        print(f'\n📍 TOTAL: {len(current_places)} lieux')
        
        # Par type
        type_stats = {}
        for place in current_places:
            name, city, place_type = place
            if place_type not in type_stats:
                type_stats[place_type] = 0
            type_stats[place_type] += 1
        
        print(f'\n🏛️ PAR TYPE:')
        for place_type, count in sorted(type_stats.items(), key=lambda x: x[1], reverse=True):
            print(f'   • {place_type}: {count}')
        
        # Comparaison avec les lieux que vous avez fournis
        print(f'\n📋 COMPARAISON AVEC VOTRE LISTE:')
        print('=' * 60)
        print('✅ Lieux que vous avez fournis:')
        print('   • Sites historiques: 16')
        print('   • Musées: 7')
        print('   • Plages: 10')
        print('   • Nature: 10')
        print('   • Lacs: 3')
        print('   • Activités: 4')
        print('   • Marchés: 3')
        print('   • Restaurants: 8')
        print('   • Bars: 8')
        print('   • Loisirs: 7')
        print('   • TOTAL: 76 lieux')
        
        print(f'\n📊 Lieux actuellement dans votre base:')
        print(f'   • Total: {len(current_places)} lieux')
        print(f'   • Types: {len(type_stats)} catégories')
        
        print(f'\n🎯 CONCLUSION:')
        if len(current_places) < 76:
            missing = 76 - len(current_places)
            print(f'   ❌ Il manque {missing} lieux!')
            print(f'   ✅ Solution: Importez les 44 nouveaux lieux avec le script')
        else:
            print(f'   ✅ Votre base contient déjà les lieux!')
        
        conn.close()
        
    except Exception as e:
        print(f'❌ Erreur: {e}')

if __name__ == "__main__":
    check_current_places()
