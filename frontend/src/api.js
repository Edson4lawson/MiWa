import axios from 'axios';

// API unique pointant vers le backend (Laravel)
// Laravel se charge de communiquer avec l'IA (Python) de serveur à serveur
const api = axios.create({
  baseURL: import.meta.env.VITE_BACKEND_API_URL || 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  },
  timeout: 40000 // 40s car la génération d'itinéraire par l'IA via Laravel peut prendre du temps
});

// Intercepteur global pour toutes les requêtes (Backend + IA scorée via backend)
api.interceptors.response.use(
  response => response,
  error => {
    if (error.code === 'ECONNABORTED') {
      error.userMessage = 'Le serveur met trop de temps à répondre (Génération IA ou Serveur lent).';
    } else if (error.response?.status === 401) {
      error.userMessage = 'Vous devez être connecté pour accéder à cette ressource.';
    } else if (error.response?.status === 503) {
      error.userMessage = "Le moteur de planification IA n'est pas disponible pour le moment.";
    } else if (error.response?.status >= 500) {
      error.userMessage = 'Erreur interne du serveur. Réessayez dans quelques instants.';
    } else if (!error.response) {
      error.userMessage = 'Impossible de joindre le serveur. Vérifiez votre connexion.';
    }
    return Promise.reject(error);
  }
);

export { api as backendApi, api as aiApi }; // On garde les deux noms pour la compatibilité avec le code existant qui importerait explicitement l'un ou l'autre
export default api;
