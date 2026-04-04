import axios from 'axios';

// API pour l'IA (Python FastAPI)
const aiApi = axios.create({
  baseURL: import.meta.env.VITE_AI_API_URL || 'http://localhost:8005',
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  },
  timeout: 35000 // 35s pour laisser le temps à l'IA de répondre
});

// API pour le backend (Laravel)
const backendApi = axios.create({
  baseURL: import.meta.env.VITE_BACKEND_API_URL || 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  },
  timeout: 10000
});

// Intercepteur global pour les erreurs IA
aiApi.interceptors.response.use(
  response => response,
  error => {
    if (error.code === 'ECONNABORTED') {
      error.userMessage = 'Le moteur IA met trop de temps à répondre. Veuillez réessayer.';
    } else if (error.response?.status === 503) {
      error.userMessage = "Le moteur IA n'est pas disponible pour le moment.";
    } else if (error.response?.status >= 500) {
      error.userMessage = 'Erreur interne du serveur IA. Réessayez dans quelques instants.';
    } else if (!error.response) {
      error.userMessage = 'Impossible de joindre le serveur IA. Vérifiez votre connexion.';
    }
    return Promise.reject(error);
  }
);

// Intercepteur global pour les erreurs Backend
backendApi.interceptors.response.use(
  response => response,
  error => {
    if (error.code === 'ECONNABORTED') {
      error.userMessage = 'Le serveur met trop de temps à répondre.';
    } else if (error.response?.status === 401) {
      error.userMessage = 'Vous devez être connecté pour accéder à cette ressource.';
    } else if (error.response?.status >= 500) {
      error.userMessage = 'Erreur interne du serveur. Réessayez dans quelques instants.';
    } else if (!error.response) {
      error.userMessage = 'Impossible de joindre le serveur. Vérifiez votre connexion.';
    }
    return Promise.reject(error);
  }
);

export { aiApi, backendApi };
export default aiApi;
