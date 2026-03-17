#!/usr/bin/env python3
"""
Script de surveillance continue des services MiWa
Redémarre automatiquement les services qui tombent
"""

import requests
import subprocess
import time
import threading
import sys
from datetime import datetime

class MiWaServiceMonitor:
    def __init__(self):
        self.services = {
            'AI Server': {
                'url': 'http://localhost:8005',
                'name': 'Serveur IA',
                'process_cmd': ['python', 'ai/main_db_simple.py'],
                'startup_time': 5,
                'max_restarts': 3
            }
        }
        self.restart_counts = {name: 0 for name in self.services.keys()}
        self.running = True
    
    def check_service(self, service_name, service_config):
        """Vérifie si un service est actif"""
        try:
            response = requests.get(service_config['url'], timeout=3)
            return response.status_code == 200
        except:
            return False
    
    def restart_service(self, service_name, service_config):
        """Redémarre un service"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔄 Redémarrage de {service_config['name']}...")
        
        try:
            # Arrêter les processus existants
            subprocess.run(['taskkill', '/F', '/IM', 'python.exe'], 
                         capture_output=True, text=True)
            time.sleep(2)
            
            # Redémarrer
            subprocess.Popen(
                service_config['process_cmd'],
                cwd='.',
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )
            
            # Attendre le démarrage
            time.sleep(service_config['startup_time'])
            
            # Vérifier
            if self.check_service(service_name, service_config):
                print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ {service_config['name']} redémarré avec succès!")
                self.restart_counts[service_name] = 0
                return True
            else:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ Échec du redémarrage de {service_config['name']}")
                self.restart_counts[service_name] += 1
                return False
                
        except Exception as e:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ Erreur: {e}")
            self.restart_counts[service_name] += 1
            return False
    
    def monitor_loop(self):
        """Boucle de surveillance"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔍 Démarrage de la surveillance MiWa...")
        print("Appuyez sur Ctrl+C pour arrêter")
        print("-" * 60)
        
        while self.running:
            for service_name, service_config in self.services.items():
                if not self.check_service(service_name, service_config):
                    if self.restart_counts[service_name] < service_config['max_restarts']:
                        self.restart_service(service_name, service_config)
                    else:
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ {service_config['name']} a échoué {service_config['max_restarts']} fois. Arrêt de la surveillance.")
                        self.running = False
                        break
            
            if self.running:
                time.sleep(30)  # Vérifier toutes les 30 secondes
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] 🛑 Surveillance arrêtée")

if __name__ == "__main__":
    monitor = MiWaServiceMonitor()
    
    try:
        monitor.monitor_loop()
    except KeyboardInterrupt:
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 🛑 Surveillance arrêtée par l'utilisateur")
        monitor.running = False
