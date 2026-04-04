# Diagnostic Ultra-Détaillé & Plan d'Action Stratégique - MiWa

Ce document constitue un audit technique approfondi du projet MiWa à l'instant T, en se basant sur le code source réel (Frontend Vue 3, Backend Laravel, et IA Python).

---

## 🔍 1. État des lieux architectural (Où en sommes-nous vraiment ?)

### 🟢 L'IA Python (`ai/main_db_simple.py`) - **Très Bon État**
- Moteur robuste connecté **directement à MySQL** via `pymysql`.
- Logique affinée existante (pénalités de distance, bonus de diversité, gestion des `popularity_score`, JSON dans `metadata`).
- Le serveur d'IA tourne sur le **port 8005**. Route: `POST /api/plan`.

### 🟡 Le Frontend Vue 3 (`frontend`) - **Presque Fini, mais confusions de ports**
- Les stores Pinia (`tripStore.js`) appellent correctement les services (`AiService` et `TripService`).
- **Problème de variables d'environnement** :
  - Le fichier `frontend/.env` contient uniquement `VITE_API_BASE_URL=http://localhost:8005/api`.
  - Mais `frontend/src/api.js` attend `VITE_AI_API_URL` et `VITE_BACKEND_API_URL`.
  - Par défaut, `backendApi` pointe sur `http://localhost:8000/api`, alors que le README demande de lancer Laravel sur le **port 8003**.

### 🟠 Le Backend Laravel (`backend`) - **Câblage partiel**
- Base de données migrée vers MySQL avec succès.
- Les routes (`api.php`) sont bien définies (Auth Sanctum, CRUD sur `TripController`, proxy vers `PlanningController`).
- **Problème Critique** : Dans `PlanningController.php`, Laravel tente de joindre l'IA sur `http://127.0.0.1:8002/plan` (mauvais port). Or l'IA tourne sur `8005`.

---

## 🗑️ 2. Ce qu'il faut EFFACER ou NETTOYER (Immédiat)

1. **La confusion des variables d'environnement dans le frontend**
   - Effacer l'actuel `frontend/.env` et recréer un fichier propre avec les bonnes variables.

2. **Les appels API codés en dur**
   - Retirer les *fallbacks* `localhost:8000` dans `api.js` si Laravel tourne sur `8003`.

3. **Les scripts redondants à la racine de `backend/`**
   - Déplacer vers un dossier `scripts/` (ex: `restore_full.php`, etc.) pour garder la racine propre.

---

## 🛠️ 3. Ce que vous devez MODIFIER (Corrections Critiques)

### Priorité 1 : Le "Câblage" des Ports et Proxy
Actuellement, l'architecture hésite entre deux schémas :
*Schéma A* : Frontend => Laravel => Python (plus sécurisé).
*Schéma B* : Frontend => Python directement (plus rapide, actuellement en place via `api.js`).

**Action Requise :**
1. **Dans `frontend/src/api.js` et `.env` :**
   Veillez à avoir ceci dans `.env` :
   ```env
   VITE_AI_API_URL=http://localhost:8005
   VITE_BACKEND_API_URL=http://localhost:8003/api
   ```
2. **Dans Laravel (`backend/app/Http/Controllers/PlanningController.php`) :**
   Changer le port en `8005` pour la communication vers l'IA :
   ```php
   // Ligne 23
   $response = Http::timeout(30)->post('http://127.0.0.1:8005/api/plan', $payload);
   ```

### Priorité 2 : Dynamiser le Dashbord Admin (`AdminSettings.vue`)
- Actuellement, le design *V3 Elite* que nous avons fait est entièrement en dur (Hardcoded HTML).
- Il faut modifier la vue pour la connecter au store (ou à Laravel) pour afficher les vraies statistiques (état du cache, activation/désactivation, et appels `AiService.checkStatus()`).

---

## ➕ 4. Ce que vous devez AJOUTER (La dernière ligne droite !)

### 1. Sauvegarde des Itinéraires (Backend)
- Si l'IA génère le plan avec succès dans le frontend, le front appelle `TripService.saveItinerary()`.
- **À faire :** Vérifier que le `TripController@store` dans Laravel valide la charge utile JSON et l'insère correctement dans les tables MySQL (avec rattachement à un `user_id`).

### 2. Le Moteur d'Export PDF (Laravel)
- La route `/trips/{trip}/export/pdf` est déclarée dans `api.php`.
- **À faire :** Installer le paquet `dompdf/dompdf` (ou `barryvdh/laravel-dompdf`) côté Laravel pour concevoir une belle vue Blade "Carnet de Voyage" capable de parser les JSON de l'itinéraire et les cracher en PDF.

### 3. Finalisation du Tunnel d'Authentification (Auth Flow)
- S'assurer que le Frontend gère bien les tokens Sanctum (stockage du token dans `localStorage` ou `Cookie`).
- Gérer l'intercepteur dans `api.js` pour injecter automatiquement `Authorization: Bearer <token>` sur les appels `backendApi`.

### 4. Insertion de Médias Réels
- Remplacer les images `via.placeholder` et les photos libres de droits (Unsplash) par le vrai contenu multimédia du Bénin dans les composants Frontend (`BeninGallery.vue`, `Home.vue`).

---

## 📋 Votre Plan d'Action Recommandé (Step-by-Step)

1. **Step 1 : Régler les variables `.env` et ports.** (Ça prend 5 min, et garantit que tout le système se parle).
2. **Step 2 : Tester l'enregistrement utilisateur.** Vérifier que Laravel crée bien l'User et renvoie un Token Sanctum.
3. **Step 3 : Tester le Flow IA Complet.** Remplir les 5 questions sur l'App -> Générer via Python -> Cliquer "Sauvegarder" -> Vérifier l'insertion dans MySQL via Laravel.
4. **Step 4 : Générateur PDF.** Développer la facture/carnet de voyage PDF pour apporter la touche "Premium".
