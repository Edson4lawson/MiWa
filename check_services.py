#!/usr/bin/env python3
"""
Script de vérification automatique des services MiWa
"""

import requests
import subprocess
import time
import sys
from urllib.parse import urlparse

class MiWaServiceChecker:
    def __init__(self):
        self.services = {
            'AI Server': {
                'url': 'http://localhost:8005',
                'name': 'Serveur IA',
                'process_cmd': ['python', 'ai/main_db_simple.py'],
                'startup_time': 10
            },
            'Frontend': {
                'url': 'http://localhost:3002',
                'name': 'Frontend Vue',
                'process_cmd': ['npm', 'run', 'dev'],
                'working_dir': 'frontend',
                'startup_time': 15
            },
            'Backend': {
                'url': 'http://localhost:8003',
                'name': 'Backend Laravel',
                'process_cmd': ['php', 'artisan', 'serve', '--port=8003'],
                'working_dir': 'backend',
                'startup_time': 10,
                'optional': True
            }
        }
    
    def check_service(self, service_name, service_config):
        """Vérifie si un service est actif"""
        try:
            response = requests.get(service_config['url'], timeout=5)
            if response.status_code == 200:
                print(f"✅ {service_config['name']}: ACTIF ({service_config['url']})")
                return True
            else:
                print(f"⚠️  {service_config['name']}: Erreur {response.status_code}")
                return False
        except requests.exceptions.RequestException:
            print(f"❌ {service_config['name']}: INACTIF ({service_config['url']})")
            return False
    
    def start_service(self, service_name, service_config):
        """Démarre un service automatiquement"""
        print(f"🚀 Démarrage de {service_config['name']}...")
        
        try:
            if service_name == 'AI Server':
                # Démarrer l'IA en arrière-plan
                subprocess.Popen(
                    service_config['process_cmd'],
                    cwd='.',
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            elif service_name == 'Frontend':
                # Démarrer le frontend
                subprocess.Popen(
                    service_config['process_cmd'],
                    cwd=service_config['working_dir'],
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            elif service_name == 'Backend':
                # Démarrer le backend
                subprocess.Popen(
                    service_config['process_cmd'],
                    cwd=service_config['working_dir'],
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            
            # Attendre le démarrage
            print(f"⏱️  Attente du démarrage ({service_config['startup_time']}s)...")
            time.sleep(service_config['startup_time'])
            
            # Revérifier
            if self.check_service(service_name, service_config):
                print(f"✅ {service_config['name']} démarré avec succès!")
                return True
            else:
                print(f"❌ {service_config['name']} n'a pas pu démarrer")
                return False
                
        except Exception as e:
            print(f"❌ Erreur lors du démarrage de {service_config['name']}: {e}")
            return False
    
    def check_all_services(self):
        """Vérifie tous les services et démarre ceux qui sont inactifs"""
        print("🔍 Vérification des services MiWa...")
        print("=" * 50)
        
        services_to_start = []
        
        # Vérifier chaque service
        for service_name, service_config in self.services.items():
            if not self.check_service(service_name, service_config):
                services_to_start.append(service_name)
        
        # Démarrer les services inactifs
        if services_to_start:
            print(f"\n🚀 Démarrage des services inactifs: {', '.join(services_to_start)}")
            print("=" * 50)
            
            for service_name in services_to_start:
                service_config = self.services[service_name]
                self.start_service(service_name, service_config)
        else:
            print("\n🎉 Tous les services sont déjà actifs!")
        
        # Vérification finale
        print(f"\n🔍 Vérification finale...")
        print("=" * 50)
        
        all_active = True
        for service_name, service_config in self.services.items():
            if not self.check_service(service_name, service_config):
                if not service_config.get('optional', False):
                    all_active = False
        
        print("\n" + "=" * 50)
        if all_active:
            print("🎉 TOUS LES SERVICES SONT ACTIFS!")
            print("\n📱 Accès rapide:")
            print("   • Application: http://localhost:3002")
            print("   • API IA: http://localhost:8005")
            print("   • Backend: http://localhost:8003")
        else:
            print("⚠️  Certains services sont inactifs")
            print("   Vérifiez les logs ci-dessus")
        
        return all_active

if __name__ == "__main__":
    checker = MiWaServiceChecker()
    success = checker.check_all_services()
    sys.exit(0 if success else 1)
