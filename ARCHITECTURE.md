# 🎨 Architecture Frontend MiWa - Guide Complet

## 📁 Structure du Projet

```
frontend/
├── src/
│   ├── components/
│   │   ├── TopNavbar.vue          # Navbar fixe avec opacité dynamique
│   │   ├── GlobeFigma.vue         # Globe décoratif CSS
│   │   ├── GlobeThree.vue         # Globe 3D interactif (Three.js)
│   │   ├── MapThree.vue           # Carte 3D avec marqueurs
│   │   ├── BeninGallery.vue       # Galerie immersive avec lightbox
│   │   ├── CarrouselSwiper.vue    # Carrousel Swiper
│   │   ├── FlowContainer.vue      # Conteneur du flow de questions
│   │   ├── FlowStep.vue           # Étape individuelle du flow
│   │   ├── PlanningBoard.vue      # Board du planning drag-drop
│   │   ├── DayColumn.vue          # Colonne jour avec vuedraggable
│   │   ├── ActivityCard.vue       # Carte activité avec badges
│   │   └── LieuCard.vue           # Carte lieu (existant)
│   │
│   ├── views/
│   │   ├── Home.vue               # Page d'accueil (/)
│   │   ├── Destination.vue        # Page destination (/destination)
│   │   ├── Experience.vue         # Page expérience (/experience)
│   │   └── Apropos.vue            # Page à propos (/apropos)
│   │
│   ├── router/
│   │   └── index.js               # Configuration Vue Router
│   │
│   ├── App.vue                    # Root component
│   ├── main.js                    # Entry point
│   └── style.css                  # Styles globaux MiWa
│
└── package.json
```

---

## 🧩 Composants Vue - Props, Slots & Events

### 1️⃣ **TopNavbar.vue**
**Description:** Navbar fixe avec opacité dynamique au scroll, menu desktop et mobile.

**Props:** Aucun  
**Slots:** Aucun  
**Events:** Aucun  
**Fonctionnalités:**
- Opacité dynamique (scroll > 50px)
- Menu burger responsive
- Navigation vers les 4 pages
- Logo avec gradient MiWa

---

### 2️⃣ **GlobeFigma.vue**
**Description:** Animation CSS de cercles concentriques avec marqueurs orbitaux.

**Props:** Aucun  
**Slots:** Aucun  
**Events:** Aucun  
**Animations:** GSAP/CSS keyframes

---

### 3️⃣ **GlobeThree.vue**
**Description:** Globe 3D interactif avec Three.js, shaders personnalisés.

**Props:** Aucun  
**Slots:** Aucun  
**Events:** Aucun  
**Fonctionnalités:**
- Globe 3D avec shader glassmorphism
- Marqueurs des villes du Bénin
- Anneaux orbitaux
- Auto-rotation

---

### 4️⃣ **BeninGallery.vue**
**Description:** Galerie immersive masonry grid avec lightbox.

**Props:** Aucun  
**Slots:** Aucun  
**Events:** Aucun  
**Fonctionnalités:**
- Grid responsive (large, medium, small)
- Hover effects avec GSAP
- Lightbox pour zoom
- Navigation prev/next
- AOS animations

---

### 5️⃣ **CarrouselSwiper.vue**
**Description:** Carrousel Swiper pour expériences.

**Props:** 
- `items` (Array) - Liste des items à afficher

**Slots:** 
- Default slot pour customiser les slides

**Events:** 
- `slide-change` - Émis lors du changement de slide

---

### 6️⃣ **FlowContainer.vue**
**Description:** Container pour les 5 étapes de questions interactives.

**Props:** Aucun  
**Slots:** Aucun  
**Events:**
- `flow-complete` - Émis avec les données collectées (Object)
- `progress-update` - Émis avec le % de progression (Number)

**Étapes:**
1. Nombre de voyageurs
2. Durée du séjour
3. Type d'expérience
4. Budget
5. Centres d'intérêt

---

### 7️⃣ **FlowStep.vue**
**Description:** Étape individuelle du flow avec navigation.

**Props:**
- `stepNumber` (Number, required) - Numéro de l'étape
- `totalSteps` (Number, required) - Total d'étapes
- `title` (String, required) - Titre de l'étape
- `subtitle` (String, optional) - Sous-titre

**Slots:**
- Default slot pour le contenu de l'étape

**Events:**
- `next` - Émis au clic sur "Suivant"
- `back` - Émis au clic sur "Retour"

---

### 8️⃣ **PlanningBoard.vue**
**Description:** Board horizontal avec colonnes de jours drag-drop.

**Props:**
- `tripData` (Object, required) - Données du voyage

**Slots:** Aucun  
**Events:**
- `update-trip` - Émis lors de modification du voyage (Object)

**Fonctionnalités:**
- Scroll horizontal
- Bouton "Ajouter un jour"

---

### 9️⃣ **DayColumn.vue**
**Description:** Colonne représentant un jour avec activités drag-drop.

**Props:**
- `dayData` (Object, required) - Données du jour
- `dayIndex` (Number, required) - Index du jour

**Slots:** Aucun  
**Events:**
- `update-day` - Émis lors de modification ({ dayIndex, updatedDay })

**Fonctionnalités:**
- Titre éditable
- Vuedraggable pour activités
- Bouton "Ajouter une activité"

---

### 🔟 **ActivityCard.vue**
**Description:** Carte activité avec type, badges, et édition inline.

**Props:**
- `activity` (Object, required) - Données de l'activité

**Slots:** Aucun  
**Events:**
- `delete` - Émis au clic sur supprimer
- `update` - Émis lors de modification (Object)

**Fonctionnalités:**
- Icônes par type (hébergement, restauration, visite)
- Badges Premium et Rating
- Édition inline (titre, description, heure)
- Couleur de bordure par type

---

### 1️⃣1️⃣ **MapThree.vue**
**Description:** Carte 3D avec marqueurs des lieux du voyage.

**Props:**
- `locations` (Array, required) - Liste des localisations

**Slots:** Aucun  
**Events:** Aucun  
**Fonctionnalités:**
- Carte Three.js
- Marqueurs cliquables
- Vue panoramique

---

## 🎨 Palette de Couleurs MiWa

```css
--miwa-quartz: #FAFAFA
--miwa-quartz-secondary: #F5F5F5
--miwa-rivera: #6B9080 (Vert principal)
--miwa-rivera-light: #A4C3B2
--miwa-rivera-dark: #4A6B5E
--miwa-violet: #9B7EBD
--miwa-violet-light: #C5B3D9
--miwa-violet-subtle: rgba(155, 126, 189, 0.1)
--miwa-text-dark: #1A1A1A
--miwa-text-muted: #6B6B6B
```

---

## 📄 Pages Vue Router

### **1. Home (/) - Accueil**
**Composants utilisés:**
- GlobeFigma
- BeninGallery

**Sections:**
- Hero avec vidéo/image immersive
- Globe Three.js interactif
- Texte émotionnel
- CTA → `/destination`
- Section transition (IA)
- Galerie inspirations

---

### **2. Destination (/destination)**
**Composants utilisés:**
- BeninGallery
- CarrouselSwiper

**Sections:**
- Hero avec intro du Bénin
- Galerie masonry (lieux phares)
- Carrousel expériences
- Panorama 360° (placeholder)
- CTA → `/experience`

**Animations:** AOS scroll, GSAP hover

---

### **3. Experience (/experience)**
**Composants utilisés:**
- FlowContainer
- FlowStep
- PlanningBoard
- DayColumn
- ActivityCard
- MapThree
- GlobeFigma (loading)

**Phases:**
1. **Flow:** Questions interactives (5 étapes)
2. **Génération:** Animation IA en cours
3. **Planning:** Board drag-drop + Map Three.js

**Fonctionnalités:**
- Drag & drop (vuedraggable)
- Badges 4★+ et Signature Premium
- Sauvegarde et export PDF

---

### **4. À propos (/apropos)**
**Composants utilisés:**
- Icônes Lucide

**Sections:**
- Hero mission
- Mission, Vision, Valeurs (3 cartes)
- Équipe (4 membres)
- Partenaires (logos)
- Témoignages (3 cartes)
- CTA → `/experience` ou `/`

---

## 🎬 Animations

### **AOS (Animate On Scroll)**
```javascript
import AOS from 'aos';
import 'aos/dist/aos.css';

onMounted(() => {
  AOS.init({
    duration: 1000,
    once: false,
    offset: 100
  });
});
```

**Exemples:**
- `data-aos="fade-up"`
- `data-aos="zoom-in"`
- `data-aos="fade-right"`
- `data-aos-delay="200"`

### **GSAP**
Pour hover effects complexes et animations séquencées.

### **Three.js**
Pour GlobeThree et MapThree.

### **Swiper**
Pour CarrouselSwiper.

---

## 🛠️ Technologies

- **Vue 3** (Composition API)
- **Vue Router 4**
- **Three.js** (Globe & Map 3D)
- **GSAP** (Animations avancées)
- **AOS** (Scroll animations)
- **Swiper** (Carrousel)
- **Vuedraggable** (Drag & drop)
- **Lucide Icons** (Icônes modernes)

---

## 🚀 Commandes

```bash
# Installation
npm install

# Dev server
npm run dev

# Build production
npm run build

# Preview production
npm run preview
```

---

## 🔗 Redirections CTA

| Page | CTA Bouton | Destination |
|------|-----------|-------------|
| Home | "Imaginer mon séjour" | `/destination` |
| Destination | "Créer mon expérience" | `/experience` |
| Experience | "Sauvegarder mon voyage" | Action locale |
| À propos | "Planifier mon séjour" | `/experience` |
| À propos | "Retour à l'accueil" | `/` |

---

## 📝 TODO / Améliorations Futures

- [ ] Intégration API backend (`planner.py` via `server.php`)
- [ ] Upload vidéos/images réelles du Bénin
- [ ] Panorama 360° interactif
- [ ] Export PDF planning
- [ ] Authentification utilisateur
- [ ] Sauvegarde cloud des voyages
- [ ] PWA pour offline
- [ ] Tests E2E (Cypress/Playwright)

---

## 🎯 Identité Visuelle

**Style:** Quartz / Glassmorphism  
**Feeling:** Premium, émotionnel, moderne  
**Typographies:**
- Titres: `Outfit` (bold, 700-900)
- Corps: `Plus Jakarta Sans` (regular, 400-600)

**Glassmorphism:**
```css
.glass {
  background: var(--miwa-glass-bg);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid var(--miwa-glass-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--miwa-glass-shadow);
}
```

---

**🎉 Votre frontend MiWa est prêt ! 🎉**

Suivez ce guide pour comprendre chaque composant et leur utilisation. Pour toute question, référez-vous aux fichiers source avec commentaires.
