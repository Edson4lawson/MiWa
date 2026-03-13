# 🤖 Guide d'Intégration Backend IA - MiWa

## 📋 Vue d'Ensemble

Ce guide explique comment connecter le frontend Vue.js au backend PHP/Python pour intégrer l'intelligence artificielle de planification de voyage.

---

## 🏗️ Architecture Backend Actuelle

D'après votre structure, vous avez :
- **Backend PHP Laravel** (`MiWa/backend/`)
- **Planificateur IA Python** (`planner.py`)
- **Bridge PHP** (`server.php`)

### Flow de Données Attendu

```
Frontend Vue.js
    ↓ (HTTP POST)
API Laravel (/api/generate-trip)
    ↓ (exec() call)
planner.py (Python AI)
    ↓ (JSON output)
API Laravel (response)
    ↓ (JSON)
Frontend Vue.js
```

---

## 🔌 Points d'Intégration Frontend

### 1️⃣ **Page Experience - Génération du Voyage**

**Fichier:** `frontend/src/views/Experience.vue`
**Ligne:** 151 - fonction `generateTrip()`

#### Code Actuel (Simulation)
```javascript
const generateTrip = async (flowData) => {
  // TODO: Appeler l'API backend pour générer le voyage
  // Pour l'instant, simulation avec des données mockées
  tripData.value = {
    destination: 'Bénin',
    duration: 7,
    travelers: flowData.travelers || 2,
    budget: flowData.budget || 'premium',
    days: [ /* ... */ ]
  };
};
```

#### Code à Implémenter (Avec API)
```javascript
const generateTrip = async (flowData) => {
  try {
    const response = await fetch('http://localhost:8000/api/generate-trip', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        travelers: flowData.travelers,
        duration: flowData.duration,
        experienceType: flowData.experienceType,
        budget: flowData.budget,
        interests: flowData.interests
      })
    });

    if (!response.ok) {
      throw new Error(`Erreur API: ${response.status}`);
    }

    const data = await response.json();
    tripData.value = data.trip;
  } catch (error) {
    console.error('Erreur génération voyage:', error);
    // Fallback sur données mockées en cas d'erreur
    tripData.value = getMockedTrip(flowData);
  }
};

// Fonction helper pour fallback
const getMockedTrip = (flowData) => {
  return {
    destination: 'Bénin',
    duration: flowData.duration || 7,
    travelers: flowData.travelers || 2,
    budget: flowData.budget || 'premium',
    days: [ /* données actuelles */ ]
  };
};
```

---

### 2️⃣ **Page Experience - Sauvegarde du Planning**

**Fichier:** `frontend/src/views/Experience.vue`
**Ligne:** 220 - fonction `savePlanning()`

#### Code à Implémenter
```javascript
const savePlanning = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/save-trip', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        trip: tripData.value,
        userId: 1 // TODO: Récupérer l'ID utilisateur authentifié
      })
    });

    if (!response.ok) {
      throw new Error(`Erreur sauvegarde: ${response.status}`);
    }

    const data = await response.json();
    alert(`Voyage sauvegardé avec succès ! ID: ${data.tripId}`);
  } catch (error) {
    console.error('Erreur sauvegarde:', error);
    alert('Erreur lors de la sauvegarde. Veuillez réessayer.');
  }
};
```

---

### 3️⃣ **Page Experience - Export PDF**

**Fichier:** `frontend/src/views/Experience.vue`
**Ligne:** 226 - fonction `exportPlanning()`

#### Code à Implémenter
```javascript
const exportPlanning = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/export-pdf', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        trip: tripData.value
      })
    });

    if (!response.ok) {
      throw new Error(`Erreur export: ${response.status}`);
    }

    // Créer un blob du PDF et le télécharger
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `miwa-voyage-benin-${Date.now()}.pdf`;
    document.body.appendChild(a);
    a.click();
    window.URL.revokeObjectURL(url);
    document.body.removeChild(a);
  } catch (error) {
    console.error('Erreur export PDF:', error);
    alert('Export PDF en cours de développement');
  }
};
```

---

## 🛠️ Configuration Backend Requise

### 1. Routes Laravel à Créer

**Fichier:** `backend/routes/api.php`

```php
<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\PlanningController;

Route::post('/generate-trip', [PlanningController::class, 'generateTrip']);
Route::post('/save-trip', [PlanningController::class, 'saveTrip']);
Route::post('/export-pdf', [PlanningController::class, 'exportPdf']);
```

### 2. Controller Laravel

**Fichier:** `backend/app/Http/Controllers/PlanningController.php`

#### Méthode `generateTrip`
```php
public function generateTrip(Request $request)
{
    $validated = $request->validate([
        'travelers' => 'required',
        'duration' => 'required|integer',
        'experienceType' => 'required|string',
        'budget' => 'required|string',
        'interests' => 'required|array'
    ]);

    // Appel au script Python planner.py
    $pythonPath = base_path('path/to/python');
    $scriptPath = base_path('planner.py');
    
    $command = escapeshellcmd("$pythonPath $scriptPath " . json_encode($validated));
    $output = shell_exec($command);
    
    $tripData = json_decode($output, true);
    
    return response()->json([
        'success' => true,
        'trip' => $tripData
    ]);
}
```

#### Méthode `saveTrip`
```php
public function saveTrip(Request $request)
{
    $validated = $request->validate([
        'trip' => 'required|array',
        'userId' => 'required|integer'
    ]);

    // Sauvegarder dans la base de données
    $trip = Trip::create([
        'user_id' => $validated['userId'],
        'data' => json_encode($validated['trip']),
        'created_at' => now()
    ]);

    return response()->json([
        'success' => true,
        'tripId' => $trip->id
    ]);
}
```

#### Méthode `exportPdf`
```php
use Barryvdh\DomPDF\Facade\Pdf;

public function exportPdf(Request $request)
{
    $validated = $request->validate([
        'trip' => 'required|array'
    ]);

    $pdf = Pdf::loadView('pdf.trip', ['trip' => $validated['trip']]);
    
    return $pdf->download('voyage-benin.pdf');
}
```

---

## 🐍 Interface Python (planner.py)

### Format d'Entrée Attendu (stdin)
```json
{
  "travelers": 2,
  "duration": 7,
  "experienceType": "cultural",
  "budget": "premium",
  "interests": ["photography", "gastronomy", "history"]
}
```

### Format de Sortie Attendu (stdout)
```json
{
  "destination": "Bénin",
  "duration": 7,
  "travelers": 2,
  "budget": "premium",
  "days": [
    {
      "day": 1,
      "title": "Arrivée à Cotonou",
      "activities": [
        {
          "id": "act-1",
          "title": "Check-in Hôtel 5★",
          "description": "Hôtel Azalaï Cotonou",
          "type": "accommodation",
          "rating": 5,
          "isPremium": true,
          "location": {
            "lat": 6.3654,
            "lng": 2.4183
          },
          "time": "14:00"
        }
      ]
    }
  ]
}
```

### Structure Python Minimale

```python
import sys
import json

def generate_trip(input_data):
    # Logique IA ici
    # Input: input_data (dict avec travelers, duration, etc.)
    # Output: trip (dict avec days, activities, etc.)
    
    trip = {
        "destination": "Bénin",
        "duration": input_data["duration"],
        "travelers": input_data["travelers"],
        "budget": input_data["budget"],
        "days": []
    }
    
    # Générer les jours et activités avec IA
    # ...
    
    return trip

if __name__ == "__main__":
    input_json = sys.argv[1]
    input_data = json.loads(input_json)
    
    trip = generate_trip(input_data)
    
    print(json.dumps(trip))
```

---

## 🔒 CORS - Configuration Nécessaire

### Backend Laravel

**Fichier:** `backend/config/cors.php`

```php
return [
    'paths' => ['api/*'],
    'allowed_methods' => ['*'],
    'allowed_origins' => ['http://localhost:5173'], // Vite dev server
    'allowed_origins_patterns' => [],
    'allowed_headers' => ['*'],
    'exposed_headers' => [],
    'max_age' => 0,
    'supports_credentials' => true,
];
```

**Fichier:** `backend/app/Http/Kernel.php`

Ajouter dans `$middleware` globaux :
```php
\Fruitcake\Cors\HandleCors::class,
```

---

## 🧪 Tester l'API Backend

### 1. Test avec cURL

```bash
curl -X POST http://localhost:8000/api/generate-trip \
  -H "Content-Type: application/json" \
  -d '{
    "travelers": 2,
    "duration": 7,
    "experienceType": "cultural",
    "budget": "premium",
    "interests": ["photography", "history"]
  }'
```

### 2. Test avec Postman

1. Créer une nouvelle requête POST
2. URL: `http://localhost:8000/api/generate-trip`
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
  "travelers": 2,
  "duration": 7,
  "experienceType": "cultural",
  "budget": "premium",
  "interests": ["photography", "history"]
}
```

---

## 📦 Créer un Service API (Optionnel mais Recommandé)

**Fichier:** `frontend/src/services/api.js`

```javascript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

export const generateTrip = async (flowData) => {
  const response = await fetch(`${API_BASE_URL}/generate-trip`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json'
    },
    body: JSON.stringify(flowData)
  });

  if (!response.ok) {
    throw new Error(`API Error: ${response.status}`);
  }

  return response.json();
};

export const saveTrip = async (tripData, userId) => {
  const response = await fetch(`${API_BASE_URL}/save-trip`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json'
    },
    body: JSON.stringify({ trip: tripData, userId })
  });

  if (!response.ok) {
    throw new Error(`API Error: ${response.status}`);
  }

  return response.json();
};

export const exportPdf = async (tripData) => {
  const response = await fetch(`${API_BASE_URL}/export-pdf`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ trip: tripData })
  });

  if (!response.ok) {
    throw new Error(`API Error: ${response.status}`);
  }

  return response.blob();
};
```

### Utilisation dans Experience.vue

```javascript
import { generateTrip as apiGenerateTrip, saveTrip as apiSaveTrip, exportPdf as apiExportPdf } from '../services/api.js';

// Dans generateTrip()
const generateTrip = async (flowData) => {
  try {
    const response = await apiGenerateTrip(flowData);
    tripData.value = response.trip;
  } catch (error) {
    console.error('Erreur:', error);
    tripData.value = getMockedTrip(flowData);
  }
};
```

---

## 🌍 Variables d'Environnement

**Fichier:** `frontend/.env`

```env
VITE_API_URL=http://localhost:8000/api
```

**Fichier:** `frontend/.env.production`

```env
VITE_API_URL=https://api.miwa.com/api
```

---

## ✅ Checklist d'Intégration

### Backend
- [ ] Routes API créées dans `routes/api.php`
- [ ] Controller `PlanningController` créé
- [ ] Méthodes `generateTrip`, `saveTrip`, `exportPdf` implémentées
- [ ] Script Python `planner.py` opérationnel
- [ ] CORS configuré pour autoriser `localhost:5173`
- [ ] Base de données avec table `trips`
- [ ] Tests API avec cURL ou Postman

### Frontend
- [ ] Service API créé dans `src/services/api.js`
- [ ] Variables d'environnement `.env` configurées
- [ ] Fonction `generateTrip()` modifiée pour appeler l'API
- [ ] Fonction `savePlanning()` modifiée pour appeler l'API
- [ ] Fonction `exportPlanning()` modifiée pour appeler l'API
- [ ] Gestion des erreurs réseau (try/catch)
- [ ] Fallback sur données mockées en cas d'erreur
- [ ] Tests end-to-end du flow complet

---

## 🐛 Debugging API

### Erreur CORS
**Symptôme:** `Access-Control-Allow-Origin` error dans la console

**Solution:**
1. Vérifier `config/cors.php`
2. Vérifier que `HandleCors` middleware est actif
3. Redémarrer le serveur Laravel

### Erreur 500 (Internal Server Error)
**Symptôme:** API retourne 500

**Solution:**
1. Vérifier les logs Laravel: `storage/logs/laravel.log`
2. Activer le debug: `APP_DEBUG=true` dans `.env` backend
3. Vérifier que `planner.py` s'exécute correctement en ligne de commande

### Timeout
**Symptôme:** La requête prend trop de temps

**Solution:**
1. Augmenter le timeout PHP: `max_execution_time` dans `php.ini`
2. Optimiser le script Python
3. Ajouter un loader/feedback dans le frontend

---

**Bonne intégration ! 🚀**
