import { aiApi } from '../api.js';

/**
 * Service pour communiquer avec l'IA de planification MiWa
 */
class AiService {
  /**
   * Générer un itinéraire personnalisé avec l'IA
   */
  static async generateItinerary(tripParams) {
    try {
      const response = await aiApi.post('/api/plan', {
        budget: tripParams.budget || 1500,
        duration: tripParams.duration || 7,
        preferences: tripParams.preferences || ['culture', 'beach'],
        travelers: tripParams.travelers || 2,
        premium: tripParams.premium || false,
        intensity: tripParams.intensity || 'balanced',
        mobility: tripParams.mobility || 'fixed',
        surprise_me: tripParams.surprise_me || false
      });

      if (response.data.success) {
        return {
          success: true,
          data: response.data
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Erreur lors de la génération',
          message: response.data.message || "L'IA n'a pas pu générer d'itinéraire"
        };
      }
    } catch (error) {
      console.error('Erreur AI Service:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de communiquer avec l'IA"
      };
    }
  }

  /**
   * Récupérer tous les lieux disponibles
   */
  static async getPlaces() {
    try {
      const response = await aiApi.get('/api/places');
      
      if (response.data.success) {
        return {
          success: true,
          data: response.data.places,
          total: response.data.total
        };
      } else {
        return {
          success: false,
          error: response.data.error
        };
      }
    } catch (error) {
      console.error('Erreur récupération lieux:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de récupérer les lieux"
      };
    }
  }

  /**
   * Vérifier le statut de l'IA
   */
  static async checkStatus() {
    try {
      const response = await aiApi.get('/');
      
      return {
        success: true,
        status: response.data.status || 'operational',
        places_loaded: response.data.places_loaded || 0,
        message: response.data.message || 'IA opérationnelle'
      };
    } catch (error) {
      console.error('Erreur statut IA:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "IA indisponible"
      };
    }
  }
}

export default AiService;
