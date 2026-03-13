import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8005/api',
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  },
  timeout: 35000 // 35s pour laisser le temps à l'IA de répondre
});

// Intercepteur global pour les erreurs
api.interceptors.response.use(
  response => response,
  error => {
    if (error.code === 'ECONNABORTED') {
      error.userMessage = 'Le serveur met trop de temps à répondre. Veuillez réessayer.';
    } else if (error.response?.status === 503) {
      error.userMessage = "Le moteur IA n'est pas disponible pour le moment.";
    } else if (error.response?.status >= 500) {
      error.userMessage = 'Erreur interne du serveur. Réessayez dans quelques instants.';
    } else if (!error.response) {
      error.userMessage = 'Impossible de joindre le serveur. Vérifiez votre connexion.';
    }
    return Promise.reject(error);
  }
);

export default api;
