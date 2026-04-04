#!/usr/bin/env python3
"""
Diagnostic complet du projet MiWa - État actuel et progression
"""

import os
import subprocess
import json
import pymysql
from datetime import datetime

def check_services():
    """Vérifier les services en cours d'exécution"""
    print("🔍 ÉTAT DES SERVICES")
    print("=" * 30)
    
    services = {
        'Frontend (Vue/Vite)': 3002,
        'Backend Laravel': 8000,
        'AI Python FastAPI': 8005
    }
    
    for service, port in services.items():
        try:
            result = subprocess.run(['netstat', '-ano'], capture_output=True, text=True, shell=True)
            if f':{port}' in result.stdout:
                print(f"✅ {service}: EN MARCHE (port {port})")
            else:
                print(f"❌ {service}: ARRÊTÉ (port {port})")
        except Exception as e:
            print(f"⚠️  {service}: ERREUR DE VÉRIFICATION - {e}")

def check_directories():
    """Analyser la structure des dossiers"""
    print("\n📁 STRUCTURE DES DOSSIERS")
    print("=" * 30)
    
    dossiers_principaux = ['frontend', 'backend', 'ai', 'A_FAIRE']
    
    for dossier in dossiers_principaux:
        if os.path.exists(dossier):
            fichiers = []
            sous_dossiers = []
            
            for item in os.listdir(dossier):
                item_path = os.path.join(dossier, item)
                if os.path.isfile(item_path):
                    fichiers.append(item)
                elif os.path.isdir(item_path):
                    sous_dossiers.append(item)
            
            print(f"✅ {dossier}/: {len(fichiers)} fichiers, {len(sous_dossiers)} sous-dossiers")
            
            # Fichiers clés par dossier
            if dossier == 'frontend':
                cles = ['package.json', 'src/api.js', 'src/router/index.js']
                for cle in cles:
                    if os.path.exists(os.path.join(dossier, cle)):
                        print(f"   ✅ {cle}")
                    else:
                        print(f"   ❌ {cle} MANQUANT")
            
            elif dossier == 'backend':
                cles = ['composer.json', 'routes/api.php', '.env']
                for cle in cles:
                    if os.path.exists(os.path.join(dossier, cle)):
                        print(f"   ✅ {cle}")
                    else:
                        print(f"   ❌ {cle} MANQUANT")
            
            elif dossier == 'ai':
                cles = ['main_db_simple.py', 'requirements.txt']
                for cle in cles:
                    if os.path.exists(os.path.join(dossier, cle)):
                        print(f"   ✅ {cle}")
                    else:
                        print(f"   ❌ {cle} MANQUANT")
        else:
            print(f"❌ {dossier}/: MANQUANT")

def check_database():
    """Vérifier l'état de la base de données"""
    print("\n🗄️  ÉTAT DE LA BASE DE DONNÉES")
    print("=" * 30)
    
    try:
        conn = pymysql.connect(
            host='127.0.0.1',
            user='root',
            password='',
            database='MIWa'
        )
        
        with conn.cursor() as cursor:
            # Nombre total de lieux
            cursor.execute("SELECT COUNT(*) FROM places WHERE deleted_at IS NULL")
            total_places = cursor.fetchone()[0]
            print(f"✅ Lieux totaux: {total_places}")
            
            # Lieux vérifiés
            cursor.execute("SELECT COUNT(*) FROM places WHERE is_verified = 1 AND deleted_at IS NULL")
            verified_places = cursor.fetchone()[0]
            print(f"✅ Lieux vérifiés: {verified_places}")
            
            # Villes uniques
            cursor.execute("SELECT COUNT(DISTINCT city) FROM places WHERE deleted_at IS NULL")
            cities_count = cursor.fetchone()[0]
            print(f"✅ Villes couvertes: {cities_count}")
            
            # Types d'activités
            cursor.execute("SELECT COUNT(DISTINCT type) FROM places WHERE deleted_at IS NULL")
            types_count = cursor.fetchone()[0]
            print(f"✅ Types d'activités: {types_count}")
            
            # Vérifier les doublons
            cursor.execute("""
                SELECT name, COUNT(*) as count 
                FROM places 
                WHERE deleted_at IS NULL 
                GROUP BY LOWER(TRIM(name)) 
                HAVING count > 1
            """)
            duplicates = cursor.fetchall()
            
            if duplicates:
                print(f"⚠️  Doublons détectés: {len(duplicates)} noms")
                for dup in duplicates[:3]:  # Afficher les 3 premiers
                    print(f"   🔴 {dup[0]}: {dup[1]} entrées")
            else:
                print("✅ Aucun doublon détecté")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erreur base de données: {e}")

def check_integration():
    """Vérifier l'intégration entre les systèmes"""
    print("\n🔗 INTÉGRATION DES SYSTÈMES")
    print("=" * 30)
    
    # Vérifier les fichiers d'intégration
    integration_points = {
        'API Frontend': 'frontend/src/api.js',
        'Router Frontend': 'frontend/src/router/index.js',
        'Routes Backend': 'backend/routes/api.php',
        'AI Main': 'ai/main_db_simple.py',
        'CORS Backend': 'backend/config/cors.php'
    }
    
    for name, path in integration_points.items():
        if os.path.exists(path):
            print(f"✅ {name}: Présent")
        else:
            print(f"❌ {name}: {path} MANQUANT")
    
    # Vérifier le contenu de l'API frontend
    api_file = 'frontend/src/api.js'
    if os.path.exists(api_file):
        with open(api_file, 'r', encoding='utf-8') as f:
            content = f.read()
            if 'localhost:8005' in content:
                print("✅ Frontend configuré pour l'AI (port 8005)")
            else:
                print("⚠️  Frontend: Configuration AI incorrecte")
            
            if 'localhost:8000' in content:
                print("✅ Frontend configuré pour Laravel (port 8000)")
            else:
                print("⚠️  Frontend: Configuration Laravel incorrecte")

def check_a_faire():
    """Analyser le dossier A_FAIRE"""
    print("\n📋 ÉTAT DU DOSSIER A_FAIRE")
    print("=" * 30)
    
    a_faire_path = 'A_FAIRE'
    if os.path.exists(a_faire_path):
        fichiers = os.listdir(a_faire_path)
        print(f"✅ Dossier A_FAIRE: {len(fichiers)} fichiers")
        
        for fichier in fichiers:
            if fichier.endswith('.md'):
                print(f"   📄 {fichier}")
                
                # Lire le contenu pour analyse
                try:
                    with open(os.path.join(a_faire_path, fichier), 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                        # Compter les tâches
                        todos = content.count('- [ ]')
                        dones = content.count('- [x]')
                        
                        if todos > 0 or dones > 0:
                            print(f"      📝 Tâches: {todos} à faire, {dones} faites")
                            
                except Exception as e:
                    print(f"      ❌ Erreur lecture: {e}")
    else:
        print("❌ Dossier A_FAIRE: MANQUANT")

def generate_progression_report():
    """Générer un rapport de progression global"""
    print("\n📊 RAPPORT DE PROGRESSION GLOBAL")
    print("=" * 30)
    
    progression = {
        'Frontend (Vue 3)': {
            'completion': 85,
            'statut': '✅ Quasiment terminé',
            'details': [
                'Design premium terminé',
                'Pages principales fonctionnelles',
                'Animations 3D implémentées',
                'Simulation IA (mock)'
            ]
        },
        'Backend (Laravel)': {
            'completion': 60,
            'statut': '🚧 En cours',
            'details': [
                'Migration MySQL réussie',
                'Modèle de données solide',
                'API partielle',
                'Manque: authentification, routes complètes'
            ]
        },
        'IA (Python/FastAPI)': {
            'completion': 75,
            'statut': '🚧 En cours avancé',
            'details': [
                'Serveur autonome fonctionnel',
                'Logique d\'itinéraire raffinée',
                'Base de données intégrée',
                'Diversité géographique améliorée'
            ]
        },
        'Intégration': {
            'completion': 30,
            'statut': '🔌 À câbler',
            'details': [
                'Frontend utilise des données mock',
                'Backend et IA non connectés',
                'CORS à configurer',
                'API à unifier'
            ]
        }
    }
    
    total_completion = 0
    for composant, info in progression.items():
        print(f"\n{info['statut']} {composant}: {info['completion']}%")
        for detail in info['details']:
            print(f"   • {detail}")
        total_completion += info['completion']
    
    moyenne_completion = total_completion / len(progression)
    print(f"\n🎯 PROGRESSION GLOBALE: {moyenne_completion:.1f}%")
    
    if moyenne_completion >= 80:
        print("🏆 EXCELLENT: Projet quasi terminé!")
    elif moyenne_completion >= 60:
        print("⚠️  BON: Projet bien avancé, reste l'intégration")
    elif moyenne_completion >= 40:
        print("🟡 MOYEN: Projet en cours, développements nécessaires")
    else:
        print("❌ DÉBUT: Projet en phase initiale")

def main():
    """Fonction principale du diagnostic"""
    print("🔍 DIAGNOSTIC COMPLET DU PROJET MIWA")
    print("=" * 50)
    print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📁 Racine: {os.getcwd()}")
    
    check_services()
    check_directories()
    check_database()
    check_integration()
    check_a_faire()
    generate_progression_report()
    
    print("\n" + "=" * 50)
    print("🎉 DIAGNOSTIC TERMINÉ")
    print("📝 Recommandation: Prioriser l'intégration Frontend ↔ Backend ↔ IA")

if __name__ == "__main__":
    main()
