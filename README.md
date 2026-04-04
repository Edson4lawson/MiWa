# 🌍 MiWa - Voyages d'Exception au Bénin

> Plateforme de voyage sur mesure pilotée par l'intelligence artificielle

![MiWa Logo](https://via.placeholder.com/150x50/6B9080/FFFFFF?text=MiWa)

---

## 📖 Description

**MiWa** est une plateforme web innovante qui utilise l'intelligence artificielle pour composer des itinéraires de voyage personnalisés au Bénin. Chaque expérience est unique, authentique et luxueuse.

### ✨ Points Forts

- 🤖 **IA Personnalisée** : Analysez vos préférences pour créer un voyage qui vous ressemble
- 🏝️ **Destination Unique** : Découvrez le Bénin autrement (culture, histoire, plages)
- 🎨 **Planning Interactif** : Drag & drop pour modifier votre itinéraire
- ⭐ **Premium 4★+** : Sélection exclusive d'hébergements et activités haut de gamme
- 📍 **Visualisation 3D** : Globe et carte Three.js pour voir votre parcours
- 📄 **Export PDF** : Téléchargez votre itinéraire complet

---

## 🚀 Démarrage Rapide

### Prérequis

- Node.js >= 18
- npm >= 9
- PHP >= 8.1 (pour le backend)
- Python >= 3.8 (pour l'IA)

### Installation Frontend

```bash
# Cloner le projet
git clone https://github.com/votre-username/miwa.git
cd miwa/frontend

# Installer les dépendances
npm install

# Lancer le serveur de développement
npm run dev
```

➡️ Ouvrir http://localhost:5173/

### Installation Backend (Optionnel)

```bash
cd ../backend

# Installer les dépendances PHP
composer install

# Configurer l'environnement
cp .env.example .env
php artisan key:generate

# Lancer le serveur Laravel
php artisan serve
```

➡️ API disponible sur http://localhost:8000/

---

## 📁 Structure du Projet

```
miwa/
├── frontend/                # Application Vue.js 3 (Port 3002)
│   ├── .env                 # Config API URL
│   └── src/                 # Composants, Views, Store
│
├── ai/                      # Serveur IA FastAPI (Port 8005)
│   ├── .env                 # Config MySQL
│   ├── main_db_simple.py    # Serveur API IA
│   └── research/            # Scripts de test et imports (anciennement racine)
│
├── backend/                 # API Laravel (Port 8003)
├── data/                    # SQL inserts et données JSON de backup
│
├── start_all_services.bat   # 🚀 Script de lancement automatique
├── ARCHITECTURE.md          # 📘 Guide complet des composants
└── BACKEND_INTEGRATION.md   # 🤖 Guide d'intégration IA
```

---

## 🎨 Design System

### Palette de Couleurs

| Nom | Hex | Usage |
|-----|-----|-------|
| Rivera (Vert) | `#6B9080` | Primaire, CTAs |
| Violet | `#9B7EBD` | Secondaire, accents |
| Quartz | `#FAFAFA` | Background, cartes |
| Text Dark | `#1A1A1A` | Titres, texte |
| Text Muted | `#6B6B6B` | Sous-titres, descriptions |

### Typographies

- **Titres** : Outfit (700-900)
- **Corps** : Plus Jakarta Sans (400-600)

### Style

- **Glassmorphism** : `backdrop-filter: blur(10px)`
- **Border Radius** : 20px (cards), 50px (buttons)
- **Ombres** : Douces et subtiles

---

## 🧩 Composants Principaux

### Navigation
- `TopNavbar` : Navbar fixe avec opacité dynamique

### Pages
- `Home` : Hero, Globe, Galerie
- `Destination` : Présentation Bénin, Galerie immersive, CTA
- `Experience` : Flow (5 questions) → IA génération → Planning drag-drop
- `Apropos` : Mission, Équipe, Témoignages

### Flow & Planning
- `FlowContainer` : 5 étapes de questions
- `FlowStep` : Étape individuelle avec navigation
- `PlanningBoard` : Board horizontal avec colonnes de jours
- `DayColumn` : Colonne jour avec activités drag-drop (vuedraggable)
- `ActivityCard` : Carte activité éditable

### 3D & Animations
- `GlobeThree` : Globe 3D interactive (Three.js)
- `MapThree` : Carte 3D avec marqueurs
- `BeninGallery` : Galerie masonry + lightbox

---

## 🛠️ Technologies

### Frontend
- **Vue 3** (Composition API)
- **Vue Router 4**
- **Vite** (Build tool)
- **Three.js** (Globe & Map 3D)
- **GSAP** (Animations avancées)
- **AOS** (Scroll animations)
- **Swiper** (Carrousel)
- **Vuedraggable** (Drag & drop)
- **Lucide Icons**

### Backend (à intégrer)
- **Laravel 10** (API REST)
- **Python 3** (IA planner)
- **MySQL** (Base de données)

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Guide complet des composants (props, slots, events) |
| [RECAP.md](./RECAP.md) | Résumé des tâches accomplies et guide de test |
| [DEBUG.md](./DEBUG.md) | Solutions aux problèmes courants |
| [BACKEND_INTEGRATION.md](./BACKEND_INTEGRATION.md) | Guide d'intégration de l'IA backend |

---

## 🧪 Tests

### Tester le Frontend

```bash
cd frontend
npm run dev
```

**Pages à tester :**
1. http://localhost:5173/ → Accueil
2. http://localhost:5173/destination → Destination
3. http://localhost:5173/experience → Experience (Flow + Planning)
4. http://localhost:5173/apropos → À propos

### Tester les Fonctionnalités

- ✅ Navbar scroll opacity
- ✅ Flow 5 questions
- ✅ Drag & drop planning
- ✅ Galerie lightbox
- ✅ Globe Three.js
- ✅ Map Three.js
- ✅ Animations AOS
- ✅ Responsive mobile

---

## 📦 Build Production

```bash
cd frontend
npm run build
```

Les fichiers optimisés seront dans `frontend/dist/`

---

## 🤝 Contribution

### Workflow Git

```bash
# Créer une branche feature
git checkout -b feature/nom-feature

# Commit
git add .
git commit -m "feat: description"

# Push
git push origin feature/nom-feature

# Créer une Pull Request sur GitHub
```

### Convention de Commits

- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage, CSS
- `refactor:` Refactoring code
- `test:` Tests

---

## 🐛 Problèmes Courants

### Le serveur ne démarre pas
```bash
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Les animations ne fonctionnent pas
Vérifier que AOS est bien importé :
```javascript
import 'aos/dist/aos.css';
```

### Drag & Drop ne marche pas
Installer la bonne version de vuedraggable :
```bash
npm install vuedraggable@next
```

➡️ **Guide complet de débogage** : [DEBUG.md](./DEBUG.md)

---

## 🚧 Roadmap

### Phase 1 : Frontend (✅ Terminé)
- [x] 4 pages complètes
- [x] Navbar dynamique
- [x] Flow interactif
- [x] Planning drag & drop
- [x] Globe & Map 3D
- [x] Galerie immersive
- [x] Responsive design

### Phase 2 : Backend IA (🚀 En cours)
- [ ] API Laravel endpoints
- [ ] Script Python planner.py
- [ ] Base de données trips
- [ ] Authentification utilisateurs
- [ ] Export PDF

### Phase 3 : Production (🔜 Bientôt)
- [ ] Déploiement Vercel/Netlify (frontend)
- [ ] Déploiement serveur (backend)
- [ ] Assets réels (photos/vidéos Bénin)
- [ ] Panorama 360° interactif
- [ ] PWA (mode hors-ligne)
- [ ] Tests E2E (Cypress)

---

## 📄 Licence

MIT License - voir [LICENSE](./LICENSE)

---

## 👥 Équipe

- **Développeur Frontend** : [Votre Nom]
- **IA Backend** : [Votre Nom]
- **Design** : Palette MiWa Quartz

---

## 📞 Contact

- **Site Web** : https://miwa.com (à venir)
- **Email** : contact@miwa.com
- **LinkedIn** : [MiWa Travel](https://linkedin.com/company/miwa)

---

**🎉 MiWa - Transformez votre vision du Bénin 🌍**

Made with ❤️ by the MiWa Team


## 🛠️ Lancement des Services

### 🚀 Lancement Automatique (Recommandé)
Un script de démarrage robuste est disponible à la racine du projet :
1. Double-cliquez sur `start_all_services.bat`.
2. Le script nettoiera les ports, installera les dépendances et lancera les 3 services dans des fenêtres séparées.

### ⌨️ Lancement Manuel

#### 1. Serveur IA (FastAPI)
- **Port** : 8005
- **Commandes** : `cd ai && python main_db_simple.py`

#### 2. Frontend (Vue 3 / Vite)
- **Port** : 3002
- **Commandes** : `cd frontend && npm run dev -- --port 3002`

#### 3. Backend (Laravel)
- **Port** : 8003
- **Commandes** : `cd backend && php artisan serve --port=8003`

---
****
**🎉 MiWa - Transformez votre vision du Bénin 🌍**