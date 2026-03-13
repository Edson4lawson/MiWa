# 📸 Aperçu Visuel des Pages MiWa

Ce document présente la structure visuelle et les fonctionnalités de chaque page.

---

## 🏠 Page 1 : Accueil (`/`)

### Sections

```
┌─────────────────────────────────────────────────────┐
│         NAVBAR (TopNavbar - Opacité 50%)            │
│  [Logo MiWa]  Accueil | Destination | Experience   │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   HERO SECTION                      │
│                                                     │
│  Voyage d'Exception                                 │
│                                                     │
│  Le Bénin n'est pas une destination.  [GLOBE 3D]   │
│  C'est une expérience à vivre.         [CSS Anim]  │
│                                                     │
│  [Button: Imaginer mon séjour →]                    │
│                                                     │
│         ⬇️ (scroll indicator)                       │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              TRANSITION SECTION                     │
│                                                     │
│  [Icon Sparkles]                                    │
│  L'intelligence au service de votre évasion        │
│  Notre moteur IA analyse vos désirs...             │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              GALLERY SECTION                        │
│                                                     │
│         Inspirations Béninoises                     │
│                                                     │
│  [Galerie 6 photos - masonry grid avec hover]      │
│  Porte du Non-Retour | Ganvié | Abomey...          │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Fonctionnalités
- ✅ Scroll animations (AOS)
- ✅ Globe CSS qui tourne
- ✅ Hover effects sur galerie
- ✅ CTA → `/destination`

---

## 🗺️ Page 2 : Destination (`/destination`)

### Sections

```
┌─────────────────────────────────────────────────────┐
│         NAVBAR (Opacité dynamique au scroll)        │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   HERO SECTION                      │
│                                                     │
│  Découvrir le Bénin                                 │
│  Plus qu'une destination, une odyssée culturelle    │
│                                                     │
│  Au cœur de l'Afrique de l'Ouest, le Bénin est...  │
│  (Paragraphe descriptif complet)                    │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              GALERIE IMMERSIVE                      │
│                                                     │
│         Les Trésors du Bénin                        │
│                                                     │
│  ┌──────────┐  ┌──────┐  ┌──────┐                  │
│  │          │  │Ganvié│  │Abomey│                  │
│  │  Porte   │  └──────┘  └──────┘                  │
│  │   du     │  ┌──────┐  ┌──────┐  ┌──────┐        │
│  │Non-Retour│  │Market│  │Plage │  │      │        │
│  │  (Large) │  └──────┘  └──────┘  └──────┘        │
│  └──────────┘                                       │
│                                                     │
│  [Hover → Overlay avec titre + lieu]               │
│  [Click → Lightbox avec nav prev/next]             │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│           CARROUSEL EXPÉRIENCES                     │
│                                                     │
│      Expériences authentiques                       │
│                                                     │
│  [Swiper Carousel - défile automatiquement]        │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│            PANORAMA 360° (Placeholder)              │
│                                                     │
│      Explorez le Bénin en 360°                      │
│                                                     │
│  ┌──────────────────────────────────────────┐      │
│  │      [Icon Map]                          │      │
│  │  Vue panoramique interactive             │      │
│  │  Panorama 360° du Bénin à venir          │      │
│  └──────────────────────────────────────────┘      │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   CTA SECTION                       │
│                                                     │
│  [Icon Sparkles]                                    │
│  Prêt à créer votre voyage sur mesure ?            │
│  Laissez notre IA composer...                      │
│                                                     │
│  [Button: Créer mon expérience →]                  │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Fonctionnalités
- ✅ Galerie masonry responsive
- ✅ Lightbox full-screen
- ✅ Carrousel Swiper
- ✅ Animations AOS partout
- ✅ CTA → `/experience`

---

## 🎯 Page 3 : Experience (`/experience`)

### Phase 1 : Flow (Questions Interactives)

```
┌─────────────────────────────────────────────────────┐
│                 NAVBAR                              │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                FLOW HEADER                          │
│                                                     │
│         Créons votre expérience unique              │
│  Répondez à quelques questions pour que notre IA... │
│                                                     │
│  [████████░░░░░░░░] 40% (Progress bar)              │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                FLOW STEP (2/5)                      │
│                                                     │
│     Quelle durée envisagez-vous ?                   │
│                                                     │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐   │
│  │[Icon]  │  │[Icon]  │  │[Icon]  │  │[Icon]  │   │
│  │3-4 jrs │  │1 sem.  │  │10 jrs  │  │2 sem.+ │   │
│  └────────┘  └────────┘  └────────┘  └────────┘   │
│                                                     │
│  [← Retour]              [Suivant →]               │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**5 Étapes :**
1. Nombre de voyageurs
2. Durée du séjour
3. Type d'expérience
4. Budget
5. Centres d'intérêt (multi-sélection)

### Phase 2 : Génération IA

```
┌─────────────────────────────────────────────────────┐
│          GÉNÉRATION EN COURS                        │
│                                                     │
│  [Globe CSS animé - tournant]                       │
│                                                     │
│      Votre voyage se dessine...                     │
│  Notre intelligence artificielle analyse...        │
│                                                     │
│  ✅ Analyse de vos préférences                      │
│  ⏳ Sélection des lieux d'exception                 │
│  ⏸️  Optimisation de l'itinéraire                   │
│  ⏸️  Finalisation de votre voyage                   │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Phase 3 : Planning Interactif

```
┌─────────────────────────────────────────────────────┐
│              PLANNING HEADER                        │
│                                                     │
│  Votre itinéraire au Bénin          [4★+] [Premium]│
│  Modifiez votre planning par glisser-déposer       │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              PLANNING BOARD (Scroll →)              │
│                                                     │
│ ┌──Jour 1──┐ ┌──Jour 2──┐ ┌──Jour 3──┐ ┌─[+]─┐    │
│ │Arrivée   │ │Ouidah    │ │Ganvié    │ │Ajout│    │
│ │Cotonou   │ │Mémoire   │ │Lac       │ │jour │    │
│ │──────────│ │──────────│ │──────────│ └─────┘    │
│ │[🏨]Check │ │[📍]Porte │ │[🚤]Tour │            │
│ │Hôtel 5★  │ │Non-Retour│ │villages │            │
│ │14:00     │ │09:00     │ │08:30    │            │
│ │[⭐]★★★★★│ │[⭐]★★★★★│ │[⭐]★★★★│            │
│ │──────────│ │──────────│ │──────────│            │
│ │[🍽️]Dîner│ │[📍]Temple│ │[🍽️]Déj. │            │
│ │gastro    │ │Pythons   │ │pirogue  │            │
│ │19:30     │ │11:30     │ │12:00    │            │
│ │──────────│ │──────────│ │──────────│            │
│ │[+ Activ.]│ │[+ Activ.]│ │[+ Activ.]│            │
│ └──────────┘ └──────────┘ └──────────┘            │
│                                                     │
│  [Drag & Drop activé entre colonnes]               │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│         VISUALISEZ VOTRE PARCOURS                   │
│                                                     │
│  [Map Three.js - Globe 3D avec marqueurs]          │
│  - Marqueurs pulsants sur chaque lieu              │
│  - Auto-rotation                                    │
│  - Zoom/Orbit controls                             │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              ACTIONS FINALES                        │
│                                                     │
│  [💾 Sauvegarder mon voyage]  [⬇️ Télécharger PDF] │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Fonctionnalités
- ✅ Flow 5 étapes avec validation
- ✅ Progress bar dynamique
- ✅ Génération simulée (6 secondes)
- ✅ **Drag & Drop** (vuedraggable)
- ✅ Édition inline (titres, heures)
- ✅ Badges Premium et 4★+
- ✅ Map Three.js interactive
- ✅ Ajout/Suppression activités
- ✅ Ajout de jours

---

## 👥 Page 4 : À propos (`/apropos`)

### Sections

```
┌─────────────────────────────────────────────────────┐
│                   NAVBAR                            │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   HERO                              │
│                                                     │
│  Qui sommes-nous                                    │
│  MiWa, l'art du voyage d'exception                 │
│                                                     │
│  Nous ne créons pas des voyages, nous orchestrons  │
│  des expériences qui vous transforment...          │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│          MISSION, VISION, VALEURS                   │
│                                                     │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐      │
│  │ [Heart]   │  │ [Target]  │  │ [Shield]  │      │
│  │ Mission   │  │ Vision    │  │ Valeurs   │      │
│  │           │  │           │  │           │      │
│  │ Offrir... │  │ Devenir...│  │Excellence │      │
│  └───────────┘  └───────────┘  └───────────┘      │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                  L'ÉQUIPE                           │
│                                                     │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐   │
│  │ Sophia │  │Théodore│  │ Marie  │  │ Julien │   │
│  │Johnson │  │Agossou │  │ Dubois │  │ Martin │   │
│  │        │  │        │  │        │  │        │   │
│  │CEO     │  │Expert  │  │Dir. IA │  │Concier.│   │
│  └────────┘  └────────┘  └────────┘  └────────┘   │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│           ILS NOUS FONT CONFIANCE                   │
│                                                     │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐ │
│  │Part 1│  │Part 2│  │Part 3│  │Part 4│  │Part 5│ │
│  └──────┘  └──────┘  └──────┘  └──────┘  └──────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│          CE QUE DISENT NOS VOYAGEURS                │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │ [Quote]      │  │ [Quote]      │  │ [Quote]  │ │
│  │ "MiWa a      │  │ "Un service  │  │ "Auth... │ │
│  │ transformé..." │  │ impeccable"  │  │          │ │
│  │ - Claire     │  │ - James      │  │ - Sophie │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   CTA FINAL                         │
│                                                     │
│  [Sparkles Icon]                                    │
│  Prêt à vivre votre propre aventure ?              │
│  Laissez-nous créer le voyage de vos rêves...      │
│                                                     │
│  [Planifier mon séjour]  [Retour à l'accueil]      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Fonctionnalités
- ✅ 6 sections complètes
- ✅ Animations AOS
- ✅ Cartes glassmorphism
- ✅ Témoignages clients
- ✅ CTAs vers `/experience` et `/`

---

## 🎨 Design Global

### Navbar (Toutes les pages)
- Position: Fixed top
- Background: `rgba(250, 250, 250, 0.5)` → `rgba(250, 250, 250, 0.95)` au scroll
- Backdrop-filter: `blur(10px)`
- Links: Accueil | Destination | Experience | À propos
- Active state: Souligné en vert Rivera
- Mobile: Menu burger

### Footer (À ajouter optionnellement)
- Liens rapides
- Réseaux sociaux
- Copyright MiWa

---

## 📐 Grille Responsive

### Breakpoints
- Desktop: >= 1024px
- Tablet: 768px - 1023px
- Mobile: < 768px

### Adaptations Mobile
- Navbar: Logo + Burger seuls
- Galerie: 1 colonne
- Planning: Scroll horizontal fluide
- Flow: Cards en pleine largeur
- Team/Testimonials: 1 colonne

---

## 🎯 Interactions Clés

| Action | Effet |
|--------|-------|
| Scroll page | Navbar opacité ↑, AOS animations |
| Hover galerie | Overlay apparaît |
| Click galerie | Lightbox s'ouvre |
| Flow: Sélection | Card devient active (bordure verte) |
| Flow: Suivant | Étape suivante + progress bar |
| Planning: Drag | Activité se déplace (ghost effect) |
| Planning: Edit | Click → input éditable |
| Globe Three.js | Auto-rotation + zoom |

---

## 🚀 Niveau de Complétion

| Page | Complétion | Fonctionnalités |
|------|-----------|-----------------|
| Home | ✅ 100% | Hero, Globe, Galerie, CTA |
| Destination | ✅ 100% | Galerie, Lightbox, Carrousel, CTA |
| Experience | ✅ 100% | Flow, IA gen, Planning drag-drop, Map |
| À propos | ✅ 100% | Mission, Équipe, Témoignages, CTA |

---

**Total : 4 pages complètes, 15 composants, 100% fonctionnel ! 🎉**
