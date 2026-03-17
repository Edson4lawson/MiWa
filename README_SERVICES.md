# 🚀 Guide de Démarrage Automatique MiWa

## 🎯 Objectif
Éviter les problèmes de connexion en démarrant et surveillant automatiquement tous les services nécessaires.

## 🛠️ Scripts Disponibles

### 1. 🚀 Démarrage Complet Automatique
```bash
start_all_services.bat
```
**Fonctionnalités:**
- ✅ Vérifie Python et Node.js
- ✅ Nettoie les processus existants
- ✅ Démarre l'IA (port 8005)
- ✅ Démarre le frontend (port 3002)
- ✅ Démarre le backend Laravel (port 8003)
- ✅ Vérifie que chaque service répond
- ✅ Affiche les URLs d'accès

### 2. 🔍 Vérification Rapide
```bash
python check_services.py
```
**Fonctionnalités:**
- ✅ Vérifie tous les services
- ✅ Démarre automatiquement ceux qui sont inactifs
- ✅ Affiche le statut de chaque service
- ✅ Donne les URLs d'accès

### 3. 🔄 Surveillance Continue
```bash
python monitor_services.py
```
**Fonctionnalités:**
- ✅ Surveille l'IA en continu
- ✅ Redémarre automatiquement si le service tombe
- ✅ Limite les redémarrages (max 3 par service)
- ✅ Affiche les logs en temps réel

## 📋 Workflow Recommandé

### 🌅 Chaque Matin (Démarrage)
1. **Double-cliquez sur** `start_all_services.bat`
2. **Attendez** que tous les services soient actifs
3. **Accédez** à http://localhost:3002

### 🔍 En Cas de Problème
1. **Exécutez** `python check_services.py`
2. **Le script** diagnostique et répare automatiquement
3. **Actualisez** votre navigateur

### 🔄 Pour une Session Longue
1. **Lancez** `python monitor_services.py` dans une fenêtre séparée
2. **Laissez-le tourner** pendant votre session de développement
3. **Il surveillera** et redémarrera l'IA si nécessaire

## 🚨 Problèmes Courants et Solutions

### ❌ "ERR_CONNECTION_REFUSED"
**Solution:** `python check_services.py`
- Le script va détecter et redémarrer l'IA automatiquement

### ❌ "AxiosError: Network Error"
**Solution:** `start_all_services.bat`
- Redémarre tous les services proprement

### ❌ L'IA ne répond plus
**Solution:** `python monitor_services.py`
- Surveillance continue avec redémarrage automatique

## 🎯 Bonnes Pratiques

### ✅ Avant de Commencer à Développer
1. Toujours utiliser `start_all_services.bat`
2. Attendre que tous les services soient "ACTIFS"
3. Garder la fenêtre ouverte (ne pas la fermer)

### ✅ Pendant le Développement
1. Si vous voyez une erreur réseau, exécutez `python check_services.py`
2. Pour les longues sessions, lancez `python monitor_services.py`

### ✅ À la Fin
1. Fermez les fenêtres de services (Ctrl+C dans chaque fenêtre)
2. Ou laissez-les tourner pour la prochaine session

## 🔧 Configuration Personnalisée

### Modifier les Ports
Dans `check_services.py` et `monitor_services.py`:
```python
'AI Server': {
    'url': 'http://localhost:8005',  # Modifier si besoin
    # ...
}
```

### Ajouter des Services
Dans les mêmes fichiers, ajoutez à `self.services`:
```python
'Nouveau Service': {
    'url': 'http://localhost:PORT',
    'name': 'Nom du Service',
    'process_cmd': ['commande', 'arguments'],
    'startup_time': 10
}
```

## 🎉 Résultat Garanti

Avec ces scripts, vous ne devriez plus jamais voir:
- ❌ `ERR_CONNECTION_REFUSED`
- ❌ `AxiosError: Network Error`
- ❌ Serveur IA non démarré

**Votre application MiWa sera toujours prête !** 🚀✨
