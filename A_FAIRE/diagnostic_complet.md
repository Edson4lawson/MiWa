# Diagnostic Complet - Projet MiWa

## 📍 Où en êtes-vous actuellement ? (L'état des lieux)

Votre projet est très bien structuré en trois grands pôles et a franchi des étapes critiques :

1. **Frontend (Vue 3 / Vite) - ✅ Quasiment terminé (Phase 1 accomplie)**
   - L'interface utilisateur est achevée avec un design haut de gamme (Glassmorphism, Vert Rivera, Violet).
   - Vos 4 pages principales (Accueil, Destination, Experience, À propos) sont fonctionnelles et esthétiques.
   - Les animations complexes (GSAP, AOS) et les éléments 3D (Globe Three.js, Map Three.js) sont implémentés.
   - Le système de drag & drop des jours pour la planification (Vuedraggable) est en place.
   - *Statut réel* : À ce stade, la page *Experience* simule encore le comportement de l'IA (données **mockées** ou en dur).

2. **Backend (Laravel - PHP) - 🚧 En cours (Phase 2 avancée)**
   - Vous avez récemment réussi la migration importante de la base de données (SQLite vers MySQL).
   - Des scripts de restauration et d'importation de lieux (`import_places.php`, etc.) traduisent que le modèle de données est désormais solide et prêt pour la vraie Data.
   - Votre backend tourne bien (port 8003) mais n'est pas encore le pont parfait attendu pour le frontend.

3. **IA de Planification (Python / FastAPI) - 🚧 En cours**
   - Votre serveur IA tourne de façon autonome (port 8005 via `main_db_simple.py`).
   - La logique d'itinéraire IA a été travaillée et raffinée pour puiser dans la vraie base de données MySQL.

---

## 🗑️ Ce que vous pouvez EFFACER

Dans le cycle de développement récent (restauration de la DB et réglages divers), vous avez accumulé certains fichiers de "debug" à la racine de votre dossier `backend`. Voici ceux que vous pouvez supprimer ou regrouper dans un dossier `backend/scripts_admin/` :
- Fichiers PHP : `restore_full.php`, `restore_db.php`, `fix_enum.php`, `fix_import.php`, `clean_db.php`, `check_places.php`, `db_status.php`, `export_places.php`, `list_dbs.php`.
- Les fichiers de logs à la racine : `install_log.txt`, `install_log2.txt`, `install_log3.txt`, `restore_output.txt`.
- Le script `test_ai.py` dans le dossier Laravel (il semble appartenir au dossier `ai/`).

---

## 🔄 Ce que vous devez MODIFIER

1. **La Simulation de l'IA dans le Frontend (`Experience.vue`)**
   - Actuellement, quand on remplit les 5 questions du flow, c'est un résultat fictif qui s'affiche. Il faut modifier la fonction `generateTrip()` pour appeler l'API Laravel (voir les instructions dans `BACKEND_INTEGRATION.md`).
2. **Images et Contenus Visuels Fictifs**
   - Remplacez les liens des images Unsplash (dans `BeninGallery.vue`, `CarrouselSwiper.vue`, etc.) par vos propres photos et vidéos professionnelles du Bénin.
3. **CORS (Partage des ressources entre origines multiples)**
   - Assurez-vous que les politiques CORS dans `backend/config/cors.php` autorisent le frontend (`http://localhost:5173`) à communiquer avec Laravel, pour éviter d’être bloqué pendant vos tests locaux.

---

## ➕ Ce que vous devez AJOUTER (Tâches Prioritaires et Futures)

1. **Intégration Plénière ('Le Câblage' - Priorité Absolue)**
   - Relier définitivement le frontend, le backend (Laravel) et l'IA (Python) avec les routes de génération : `/api/generate-trip`.
   - Créer et tester les routes CRUD restantes telles que `/api/save-trip` (sauvegarder l'itinéraire).

2. **Système de Connexion et Profil (Authentification & Social OAuth)**
   - Il faut une notion d'utilisateur connecté (se connecter/s'inscrire) afin de rattacher une sauvegarde de voyage à une personne (`User ID` en base de données).
   - **NOUVEAU** : Câbler une connexion sociale OAuth (Google/Facebook) pour fluidifier drastiquement l'enregistrement des utilisateurs.

3. **Génération Moteur PDF**
   - Implémenter la création du document imprimable (route `/api/export-pdf`) via l'extension Laravel DOMPDF (ou une solution équivalente) pour que les clients aient leur carnet de voyage en document physique ou consultable hors ligne.

4. **Amélioration Tactique de l'IA** 
   - Finir l'affinage géographique : veiller à ce que l'IA ne répète pas les lieux d'un jour à l'autre, et calcule la proximité entre les activités et l'hébergement afin de minimiser le temps de trajet en journée.

5. **Dashboard Administrateur Premium**
   - Mettre en place un espace protégé (RBAC/Middleware) avec un design UX ultra-premium pour gérer les lieux, utilisateurs, et monitorer les KPIs.
