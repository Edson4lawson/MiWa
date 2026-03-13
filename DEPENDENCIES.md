# 📦 Dépendances MiWa Frontend

## Vue d'ensemble

Voici la liste complète des packages npm utilisés dans le projet MiWa, avec leur utilité et version.

---

## 🎨 Core Framework

### **Vue 3** - ^3.5.24
**Utilité:** Framework JavaScript progressif pour construire des interfaces utilisateur  
**Où:** Partout dans l'application  
**Documentation:** https://vuejs.org/

### **Vue Router** - ^4.6.4
**Utilité:** Routeur officiel pour Vue.js, gère la navigation entre les pages  
**Où:** 
- `src/router/index.js` (configuration)
- Navigation navbar, redirections CTA

**Routes:**
- `/` → Home
- `/destination` → Destination
- `/experience` → Experience
- `/apropos` → Apropos

**Documentation:** https://router.vuejs.org/

---

## 🛠️ Build Tool

### **Vite** - ^7.2.4
**Utilité:** Build tool ultra-rapide avec HMR (Hot Module Replacement)  
**Où:** 
- `vite.config.js`
- `npm run dev`, `npm run build`

**Plugin Vue:** @vitejs/plugin-vue - ^6.0.1

**Documentation:** https://vitejs.dev/

---

## 🎭 Animations & Effects

### **AOS (Animate On Scroll)** - ^2.3.4
**Utilité:** Animations au scroll (fade-up, zoom-in, fade-right, etc.)  
**Où:**
- Home.vue (sections)
- Destination.vue (galerie, hero)
- Experience.vue (flow, planning)
- Apropos.vue (toutes sections)

**Animations utilisées:**
- `data-aos="fade-up"`
- `data-aos="zoom-in"`
- `data-aos="fade-right"`
- `data-aos="fade-left"`
- `data-aos-delay="200"`

**Documentation:** https://michalsnik.github.io/aos/

---

### **GSAP (GreenSock Animation Platform)** - ^3.14.2
**Utilité:** Animations JavaScript avancées (tweens, timelines)  
**Où:**
- Hover effects complexes
- Animations séquencées
- Transitions custom

**Documentation:** https://greensock.com/gsap/

---

### **Tween.js** - ^25.0.0
**Utilité:** Bibliothèque de tweening pour animations fluides  
**Où:**
- MapThree.vue (animations des marqueurs pulsants)
- Animations des halos sur le globe

**Documentation:** https://github.com/tweenjs/tween.js

---

## 🌍 3D Graphics

### **Three.js** - ^0.182.0
**Utilité:** Bibliothèque 3D JavaScript pour WebGL  
**Où:**
- **GlobeThree.vue** : Globe 3D avec shaders personnalisés
- **MapThree.vue** : Carte 3D avec marqueurs des lieux du voyage

**Fonctionnalités:**
- Géométries (SphereGeometry, RingGeometry)
- Matériaux (ShaderMaterial, MeshPhongMaterial)
- Lumières (AmbientLight, PointLight)
- OrbitControls (rotation/zoom)

**Documentation:** https://threejs.org/

---

## 🎠 Carousel

### **Swiper** - ^12.1.0
**Utilité:** Carrousel moderne et tactile  
**Où:**
- **CarrouselSwiper.vue** : Carrousel des expériences (page Destination)

**Fonctionnalités:**
- Auto-play
- Navigation prev/next
- Pagination dots
- Responsive

**Documentation:** https://swiperjs.com/

---

## 🔀 Drag & Drop

### **Vuedraggable** - ^4.1.0
**Utilité:** Drag & drop pour Vue 3 (wrapper de Sortable.js)  
**Où:**
- **DayColumn.vue** : Drag & drop des activités entre les jours du planning

**Fonctionnalités:**
- Drag & drop entre colonnes
- Ghost effect
- Animations de transition
- Multi-group support

**Installation:**
```bash
npm install vuedraggable@next
```

**Documentation:** https://github.com/SortableJS/vue.draggable.next

---

## 🎨 Icons

### **Lucide Vue Next** - ^0.563.0
**Utilité:** Bibliothèque d'icônes modernes pour Vue 3  
**Où:** Partout dans l'application

**Icônes utilisées:**
- Navigation: `ArrowRight`, `ChevronLeft`, `ChevronRight`, `Menu`, `X`
- Actions: `Save`, `Download`, `Plus`, `Star`, `Award`
- Status: `CheckCircle`, `Loader2`
- Social: `Heart`, `Target`, `Shield`
- Content: `Sparkles`, `Users`, `Calendar`, `Map`, `Quote`
- Places: `Landmark`, `Palmtree`, `Camera`, `UtensilsCrossed`, `Music`, `ShoppingBag`
- Types: `Hotel`, `Gem`, `Clock`, `MapPin`, `User`, `Building2`

**Documentation:** https://lucide.dev/

---

## 🌐 API & HTTP

### **Axios** - ^1.13.4
**Utilité:** Client HTTP pour faire des requêtes API  
**Où:**
- `src/api.js` (à créer pour l'intégration backend)
- Appels futurs vers Laravel API

**Usage prévu:**
```javascript
import axios from 'axios';

axios.post('/api/generate-trip', flowData)
  .then(response => tripData.value = response.data.trip)
  .catch(error => console.error(error));
```

**Documentation:** https://axios-http.com/

---

## 📋 Résumé des Dépendances

### Dependencies (Production)

| Package | Version | Taille | Utilité |
|---------|---------|--------|---------|
| vue | ^3.5.24 | ~500KB | Framework core |
| vue-router | ^4.6.4 | ~100KB | Routing |
| three | ^0.182.0 | ~1.2MB | 3D graphics |
| gsap | ^3.14.2 | ~150KB | Animations |
| aos | ^2.3.4 | ~50KB | Scroll animations |
| swiper | ^12.1.0 | ~200KB | Carrousel |
| vuedraggable | ^4.1.0 | ~30KB | Drag & drop |
| lucide-vue-next | ^0.563.0 | ~150KB | Icônes |
| @tweenjs/tween.js | ^25.0.0 | ~20KB | Tweening |
| axios | ^1.13.4 | ~100KB | HTTP client |

**Total estimé:** ~2.5 MB (non compressé)

### DevDependencies (Développement)

| Package | Version | Utilité |
|---------|---------|---------|
| @vitejs/plugin-vue | ^6.0.1 | Plugin Vite pour Vue |
| vite | ^7.2.4 | Build tool |

---

## 🚀 Installation

### Installation Complète
```bash
npm install
```

### Installation par Catégorie

**Core:**
```bash
npm install vue@^3.5.24 vue-router@^4.6.4
```

**Animations:**
```bash
npm install aos@^2.3.4 gsap@^3.14.2 @tweenjs/tween.js@^25.0.0
```

**3D:**
```bash
npm install three@^0.182.0
```

**UI Components:**
```bash
npm install swiper@^12.1.0 vuedraggable@4.1.0 lucide-vue-next@^0.563.0
```

**HTTP:**
```bash
npm install axios@^1.13.4
```

**Dev Tools:**
```bash
npm install --save-dev vite@^7.2.4 @vitejs/plugin-vue@^6.0.1
```

---

## ⚠️ Notes Importantes

### Vuedraggable
**Attention:** Pour Vue 3, utilisez obligatoirement `vuedraggable@next` (version 4.x)

```bash
npm install vuedraggable@next
```

❌ Ne PAS utiliser : `vuedraggable@2.x` (pour Vue 2 uniquement)

### AOS CSS
N'oubliez pas d'importer le CSS dans les fichiers Vue :

```javascript
import 'aos/dist/aos.css';
```

### Three.js Bundle Size
Three.js est lourd (~1.2MB). Pour optimiser :
- Importer uniquement les modules nécessaires
- Activer tree-shaking dans Vite
- Utiliser code-splitting

Exemple d'import optimisé :
```javascript
import { Scene, PerspectiveCamera, WebGLRenderer } from 'three';
```

---

## 🔄 Mises à Jour

### Vérifier les mises à jour disponibles
```bash
npm outdated
```

### Mettre à jour toutes les dépendances (avec précaution)
```bash
npm update
```

### Mettre à jour une dépendance spécifique
```bash
npm install vue@latest
```

---

## 🐛 Troubleshooting

### Erreur : Cannot find module 'X'
**Solution:** Installer le package manquant
```bash
npm install <package-name>
```

### Type errors avec Three.js
**Solution:** Installer les types TypeScript (si utilisé)
```bash
npm install --save-dev @types/three
```

### Vuedraggable ne fonctionne pas
**Solution:** Vérifier la version (doit être 4.x)
```bash
npm list vuedraggable
npm install vuedraggable@next --force
```

### AOS animations ne s'affichent pas
**Solutions:**
1. Vérifier que `import 'aos/dist/aos.css'` est présent
2. Vérifier que `AOS.init()` est appelé dans `onMounted()`
3. Vérifier les attributs `data-aos` sur les éléments

---

## 📊 Bundle Analysis

### Analyser la taille du bundle
```bash
npm run build
```

Le build affichera :
```
dist/assets/index-abc123.js  250.00 kB
dist/assets/vendor-def456.js  1.20 MB
```

### Optimisations possibles
- Lazy loading des routes
- Code splitting par page
- Dynamic imports pour Three.js
- Tree-shaking automatique (Vite)

---

## ✅ Checklist de Vérification

Après `npm install`, vérifier que :

- [ ] `node_modules/` existe
- [ ] `package-lock.json` est créé/mis à jour
- [ ] Aucune erreur dans le terminal
- [ ] `npm run dev` démarre sans erreur
- [ ] Aucune warning de peer dependencies

---

## 📚 Ressources

- [Vue 3 Docs](https://vuejs.org/)
- [Vite Docs](https://vitejs.dev/)
- [Three.js Docs](https://threejs.org/)
- [GSAP Docs](https://greensock.com/)
- [npm Docs](https://docs.npmjs.com/)

---

**Package.json complet disponible dans `frontend/package.json`** 📄
