# 🐛 Guide de Débogage MiWa Frontend

## ✅ Vérifications de Base

### 1. Le serveur démarre-t-il ?
```bash
cd frontend
npm run dev
```

**Attendu:** `VITE v7.x.x ready in XXXXms` + URL `http://localhost:5173/`

**Si erreur:**
- `npm install` → Réinstaller les dépendances
- Vérifier que Node.js >= 18 est installé
- Supprimer `node_modules` et `package-lock.json`, puis `npm install`

---

### 2. Y a-t-il des erreurs dans la console navigateur ?

Ouvrez `http://localhost:5173/` puis **F12** → onglet Console

**Erreurs potentielles et solutions:**

#### `Module not found: vuedraggable`
```bash
cd frontend
npm install vuedraggable@next
```

#### `Cannot find module 'aos'` ou `aos/dist/aos.css`
```bash
npm install aos
```

#### `Cannot find module 'swiper'`
```bash
npm install swiper
```

#### `Cannot find module 'gsap'`
```bash
npm install gsap
```

#### `Cannot find module 'three'`
```bash
npm install three
```

#### `Cannot find module 'lucide-vue-next'`
```bash
npm install lucide-vue-next
```

---

### 3. Les routes fonctionnent-elles ?

Testez manuellement chaque route :
- http://localhost:5173/ → Page Home
- http://localhost:5173/destination → Page Destination
- http://localhost:5173/experience → Page Experience
- http://localhost:5173/apropos → Page À propos

**Si 404 / page blanche:**
- Vérifiez que `src/router/index.js` existe
- Vérifiez que `main.js` utilise bien le router: `app.use(router)`

---

## 🔍 Problèmes Connus et Solutions

### Problème 1: Navbar ne change pas d'opacité au scroll

**Cause:** Event listener scroll non attaché

**Solution:**
- Vérifier dans TopNavbar.vue que `onMounted(() => { window.addEventListener('scroll', handleScroll); })` existe
- Recharger la page (Ctrl+R)

**Test:**
1. Ouvrir la page d'accueil
2. Scroll vers le bas
3. La navbar doit devenir plus opaque (background-color plus visible)

---

### Problème 2: Drag & Drop ne fonctionne pas

**Cause:** Vuedraggable mal installé

**Solution:**
```bash
npm uninstall vuedraggable
npm install vuedraggable@next
```

**Test:**
1. Aller sur `/experience`
2. Compléter les 5 questions du flow
3. Attendre la génération (~6 secondes)
4. Essayer de drag une activité vers un autre jour
5. L'activité doit se déplacer

---

### Problème 3: Globe Three.js ne s'affiche pas

**Cause:** Three.js mal chargé ou canvas non créé

**Solution:**
1. Vérifier la console pour erreurs Three.js
2. Installer: `npm install three`
3. Vérifier que `GlobeThree.vue` a bien un `ref="globeContainer"`

**Test:**
1. Page d'accueil: le globe CSS (cercles) doit tourner
2. Page experience > planning: le globe 3D de la map doit s'afficher

---

### Problème 4: Les images de la galerie ne chargent pas

**Cause:** URLs Unsplash bloquées ou réseau lent

**Solution:**
- Remplacer les URLs Unsplash dans `BeninGallery.vue` et `Destination.vue` par des images locales
- Ou attendre le chargement (lazy loading activé)

**Test:**
1. Aller sur `/destination`
2. Les 6 images de la galerie doivent se charger progressivement

---

### Problème 5: AOS animations ne fonctionnent pas

**Cause:** CSS AOS non importé ou AOS.init() non appelé

**Solution:**
- Vérifier que `import 'aos/dist/aos.css';` existe dans les pages
- Vérifier que `AOS.init()` est appelé dans `onMounted()`

**Test:**
1. Scroll sur n'importe quelle page
2. Les éléments doivent apparaître en fade-up, zoom-in, etc.

---

### Problème 6: Le flow ne passe pas à la phase suivante

**Cause:** Données non sélectionnées ou event non émis

**Solution:**
- Dans FlowContainer.vue, vérifier que chaque `handleStepX` émet bien `flow-complete`
- Vérifier que `currentPhase.value = 'generating'` après flow

**Debug dans console:**
```javascript
// Dans Experience.vue, ligne 132
console.log('Flow completed with data:', flowData);
```

**Test:**
1. Page `/experience`
2. Sélectionner "En couple" (étape 1)
3. Cliquer "Suivant" → doit passer à l'étape 2
4. Compléter toutes les étapes
5. Cliquer "Générer mon voyage" → phase génération démarre

---

### Problème 7: Lightbox galerie ne s'ouvre pas

**Cause:** Event click non capturé ou lightboxOpen non modifié

**Solution:**
- Vérifier dans BeninGallery.vue que `@click="openLightbox(index)"` existe
- Vérifier que `lightboxOpen.value = true` dans openLightbox()

**Test:**
1. Page `/destination`
2. Cliquer sur une image de la galerie
3. Le lightbox doit s'ouvrir en overlay noir
4. Boutons prev/next doivent fonctionner

---

## 🛠️ Outils de Debug Utiles

### 1. Vue DevTools
Installer l'extension Vue DevTools pour Chrome/Firefox

**Utilisation:**
- F12 → onglet "Vue"
- Inspecter les composants
- Voir les props, data, computed
- Observer les events

### 2. Console Logging
Ajouter des console.log dans les fichiers Vue :

```javascript
// Dans n'importe quelle méthode
console.log('Valeur de tripData:', tripData.value);
console.log('Current phase:', currentPhase.value);
```

### 3. Hot Module Replacement (HMR)
Vite recharge automatiquement le navigateur à chaque sauvegarde.

**Si HMR ne fonctionne pas:**
- Redémarrer le serveur Vite: Ctrl+C puis `npm run dev`
- Vider le cache navigateur: Ctrl+Shift+R

---

## 📞 Checklist de Débogage

Quand quelque chose ne fonctionne pas :

- [ ] Vérifier la console navigateur (F12)
- [ ] Vérifier le terminal Vite (erreurs de compilation)
- [ ] Vérifier que tous les packages sont installés (`npm install`)
- [ ] Vérifier que les imports sont corrects
- [ ] Vérifier que les props correspondent aux attentes du composant
- [ ] Tester avec Vue DevTools
- [ ] Redémarrer Vite (`Ctrl+C` puis `npm run dev`)
- [ ] Vider le cache (Ctrl+Shift+R)

---

## 🧪 Commandes de Test

### Vérifier les dépendances installées
```bash
npm list vue vue-router three gsap aos swiper vuedraggable lucide-vue-next
```

### Rebuild complet
```bash
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Build production (tester les erreurs de build)
```bash
npm run build
```

---

## 🚨 Erreurs Critiques à Résoudre IMMÉDIATEMENT

### ❌ "Cannot read property of undefined"
Souvent causé par un prop non passé ou un objet null.

**Solution:** Toujours vérifier avec `v-if` avant d'accéder à des propriétés :
```vue
<div v-if="tripData && tripData.days">
  <!-- contenu -->
</div>
```

### ❌ "Hydration mismatch"
Pas applicable ici (SSR non utilisé dans Vite)

### ❌ "Maximum call stack size exceeded"
Boucle infinie, souvent dans un watch() ou computed().

**Solution:** Vérifier les watch() et ne pas modifier les données observées dans le watch() lui-même.

---

## 💡 Bonnes Pratiques de Debug

1. **Isoler le problème:** Tester un composant à la fois
2. **Console.log partout:** N'hésitez pas à logger
3. **Vérifier les types:** `typeof`, `Array.isArray()`
4. **Lire les messages d'erreur:** Ils indiquent souvent la ligne exacte
5. **Tester dans l'ordre:** Home → Destination → Experience → Apropos
6. **Network tab:** Vérifier les requêtes HTTP (images, API)

---

## 📚 Documentation de Référence

- [Vue 3 Docs](https://vuejs.org/)
- [Vue Router](https://router.vuejs.org/)
- [Three.js](https://threejs.org/)
- [GSAP](https://greensock.com/gsap/)
- [AOS](https://michalsnik.github.io/aos/)
- [Swiper](https://swiperjs.com/)
- [Vuedraggable](https://github.com/SortableJS/vue.draggable.next)

---

**Bon débogage ! 🐞✨**
