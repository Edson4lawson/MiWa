#!/usr/bin/env python3
"""
Script pour nettoyer les doublons dans la base de données MySQL
"""

import pymysql
import json
from collections import defaultdict

# Configuration de la base de données
db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306
}

def find_duplicates():
    """Trouver les doublons dans la base de données"""
    
    print("🔍 RECHERCHE DES DOUBLONS DANS LA BASE DE DONNÉES")
    print("=" * 50)
    
    try:
        conn = pymysql.connect(**db_config)
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            # Récupérer tous les lieux
            cursor.execute("""
                SELECT id, name, city, type, gps_lat, gps_lng, 
                       popularity_score, is_verified, created_at
                FROM places 
                WHERE deleted_at IS NULL
                ORDER BY name, created_at
            """)
            places = cursor.fetchall()
            
            print(f"📍 Total lieux trouvés: {len(places)}")
            
            # Grouper par nom (ignorer la casse et les espaces)
            name_groups = defaultdict(list)
            for place in places:
                normalized_name = place['name'].strip().lower()
                name_groups[normalized_name].append(place)
            
            # Trouver les doublons
            duplicates = {}
            for name, group in name_groups.items():
                if len(group) > 1:
                    duplicates[name] = group
            
            print(f"\n🔴 DOUBLONS TROUVÉS: {len(duplicates)} noms en double")
            
            if duplicates:
                print("\n📋 LISTE DES DOUBLONS:")
                for i, (name, group) in enumerate(duplicates.items(), 1):
                    print(f"\n{i}. {name} ({len(group)} entrées):")
                    for j, place in enumerate(group, 1):
                        status = "✅" if place['is_verified'] else "❌"
                        print(f"   {j}. ID: {place['id']} | {place['city']} | "
                              f"Score: {place['popularity_score']} | {status}")
                
                # Recommandations de nettoyage
                print(f"\n🛠️  RECOMMANDATIONS DE NETTOYAGE:")
                for name, group in duplicates.items():
                    # Garder le plus récent et le mieux noté
                    best_place = max(group, key=lambda x: (x['popularity_score'], x['created_at']))
                    places_to_remove = [p for p in group if p['id'] != best_place['id']]
                    
                    print(f"\n📍 {name}:")
                    print(f"   ✅ Garder: ID {best_place['id']} (Score: {best_place['popularity_score']})")
                    for place in places_to_remove:
                        print(f"   ❌ Supprimer: ID {place['id']} (Score: {place['popularity_score']})")
                
                return duplicates
            
            else:
                print("✅ AUCUN DOUBLON TROUVÉ!")
                return {}
    
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return {}

def clean_duplicates():
    """Nettoyer les doublons en supprimant les entrées les plus anciennes/moins populaires"""
    
    print("\n🧹 NETTOYAGE DES DOUBLONS")
    print("=" * 30)
    
    try:
        conn = pymysql.connect(**db_config)
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            # Récupérer tous les lieux
            cursor.execute("""
                SELECT id, name, city, type, gps_lat, gps_lng, 
                       popularity_score, is_verified, created_at
                FROM places 
                WHERE deleted_at IS NULL
                ORDER BY name, created_at
            """)
            places = cursor.fetchall()
            
            # Grouper par nom
            name_groups = defaultdict(list)
            for place in places:
                normalized_name = place['name'].strip().lower()
                name_groups[normalized_name].append(place)
            
            # Traiter chaque groupe de doublons
            total_removed = 0
            for name, group in name_groups.items():
                if len(group) > 1:
                    # Garder le meilleur (plus populaire + plus récent)
                    best_place = max(group, key=lambda x: (x['popularity_score'], x['created_at']))
                    places_to_remove = [p for p in group if p['id'] != best_place['id']]
                    
                    # Supprimer les doublons (soft delete)
                    for place in places_to_remove:
                        cursor.execute("""
                            UPDATE places 
                            SET deleted_at = NOW() 
                            WHERE id = %s
                        """, (place['id'],))
                        print(f"   ❌ Supprimé: {place['name']} (ID: {place['id']})")
                        total_removed += 1
            
            conn.commit()
            print(f"\n✅ Nettoyage terminé! {total_removed} doublons supprimés")
            
            # Vérification finale
            cursor.execute("SELECT COUNT(*) as total FROM places WHERE deleted_at IS NULL")
            remaining = cursor.fetchone()['total']
            print(f"📍 Lieux restants: {remaining}")
            
            return total_removed
    
    except Exception as e:
        print(f"❌ Erreur lors du nettoyage: {e}")
        return 0

def verify_cleaning():
    """Vérifier que le nettoyage a fonctionné"""
    
    print("\n🔍 VÉRIFICATION DU NETTOYAGE")
    print("=" * 30)
    
    try:
        conn = pymysql.connect(**db_config)
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            # Compter les lieux restants
            cursor.execute("SELECT COUNT(*) as total FROM places WHERE deleted_at IS NULL")
            total = cursor.fetchone()['total']
            
            # Vérifier s'il reste des doublons
            cursor.execute("""
                SELECT name, COUNT(*) as count 
                FROM places 
                WHERE deleted_at IS NULL 
                GROUP BY LOWER(TRIM(name)) 
                HAVING count > 1
            """)
            remaining_duplicates = cursor.fetchall()
            
            print(f"📍 Lieux restants: {total}")
            print(f"🔴 Doublons restants: {len(remaining_duplicates)}")
            
            if remaining_duplicates:
                print("\n⚠️  DOUBLONS RESTANTS:")
                for dup in remaining_duplicates:
                    print(f"   • {dup['name']}: {dup['count']} entrées")
            else:
                print("✅ NETTOYAGE RÉUSSI - PLUS AUCUN DOUBLON!")
            
            return len(remaining_duplicates) == 0
    
    except Exception as e:
        print(f"❌ Erreur lors de la vérification: {e}")
        return False

if __name__ == "__main__":
    print("🔧 UTILITAIRE DE NETTOYAGE DE LA BASE MIWA")
    print("=" * 50)
    
    # Étape 1: Trouver les doublons
    duplicates = find_duplicates()
    
    if duplicates:
        # Étape 2: Proposer le nettoyage
        response = input("\n🤔 Voulez-vous nettoyer ces doublons? (y/n): ")
        if response.lower() == 'y':
            # Étape 3: Nettoyer
            removed = clean_duplicates()
            
            # Étape 4: Vérifier
            success = verify_cleaning()
            
            if success:
                print("\n🎉 NETTOYAGE TERMINÉ AVEC SUCCÈS!")
                print("🚀 Vous pouvez maintenant relancer l'IA Miwa")
            else:
                print("\n⚠️  NETTOYAGE PARTIEL - Des doublons restent")
        else:
            print("\n👍 Nettoyage annulé")
    else:
        print("\n✅ LA BASE DE DONNÉES EST DÉJÀ PROPRE!")
