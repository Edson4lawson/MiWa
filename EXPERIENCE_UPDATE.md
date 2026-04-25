# 🚀 Mise à Jour Expérience : Micro-Questions & Flow Immersif

La section "Expérience" a été entièrement revue pour correspondre à votre vision d'un flow fluide, visuel et immersif.

---

## 1️⃣ Nouveautés UX / UI

### ✨ Effet "Tilt 3D" (GSAP)
Chaque option est désormais un composant intelligent (`FlowOption.vue`) qui réagit au survol de la souris avec un effet de **perspective 3D**, rendant l'expérience tactile et moderne.

### 🖼️ Visuel & Iconographie
Chaque réponse est illustrée par une icône spécifique (Lucide) et une description claire, évitant les longs textes. 

### ⚡ Navigation Rapide
- **Sélection unique** (Profil, Durée, Budget...) : Passe automatiquement à la question suivante après 400ms.
- **Sélection multiple** (Activités, Lieux...) : Vous choisissez plusieurs cartes, puis validez manuellement.

---

## 2️⃣ Les 8 Questions Intégrées

Le flow capture désormais précisément le besoin utilisateur en 8 étapes :

| Étape | Question | Options (Exemples) | Type |
|-------|----------|-------------------|------|
| **1. Profil** | Quel type de voyageur ? | Solo, Couple, Famille, Business | Unique |
| **2. Durée** | Combien de temps ? | 1-3j, 1 sem, 10j, 2 sem+ | Unique |
| **3. Budget** | Quel budget global ? | Eco, Confort, Premium, Luxe | Unique |
| **4. Hébergement** | Où dormir ? | Palace 5★, Boutique, Éco-Lodge, Villa | Unique |
| **5. Transport** | Comment se déplacer ? | Chauffeur Privé (Oui), Autonomie (Non) | Unique |
| **6. Restauration** | Envies culinaires ? | Gastro, Local, Casual, Festif | Multi |
| **7. Activités** | Quoi faire ? | Culture, Nature, Aventure, Détente | Multi |
| **8. Lieux** | Incontournables ? | Ouidah, Ganvié, Abomey... | Multi |

---

## 3️⃣ Structure de Sortie (JSON)

À la fin du flow, l'application génère un objet JSON structuré, prêt pour votre backend Python (`planner.py`).

**Exemple de sortie réelle :**

```json
{
  "profil": "Couple",
  "duree": "1 semaine",
  "budget": "Premium",
  "hebergement": "Hotel 5*",
  "transport": true,
  "restauration": ["Gastronomique", "Local"],
  "activites": ["Culture", "Détente"],
  "lieux_prioritaires": ["Ouidah", "Ganvie"]
}
```

---

## 4️⃣ Génération & Simulation

L'IA simulée dans `Experience.vue` prend maintenant en compte ces paramètres :
- La **durée** du planning s'adapte (3, 7, 10, 14 jours).
- Le **nombre de voyageurs** est déduit du profil (Couple = 2, Famille = 4...).
- Les **activités** proposées reflètent les choix (Dîner Gastro vs Local).
- L'**hébergement** dans le planning affiche le choix fait (ex: "Check-in Eco-Lodge").

---

## 🧪 Comment Tester ?

1. Aller sur http://localhost:5173/experience
2. Répondre aux questions (observez l'effet 3D sur les cartes !).
3. À la fin, la génération se lance.
4. Le planning généré reflètera vos choix (ex: **choisissez** "Eco-Lodge", le jour 1 affichera "Check-in Eco-Lodge").

---

**C'est une base UX très solide pour la suite !** 🚀
