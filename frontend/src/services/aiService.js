import { aiApi } from '../api.js';

/**
 * Service pour communiquer avec l'IA de planification MiWa (désormais via Backend)
 */
class AiService {
  /**
   * Générer un itinéraire personnalisé avec l'IA via Laravel
   */
  static async generateItinerary(tripParams) {
    try {
      // baseURL contient déjà /api
      const response = await aiApi.post('/plan', {
        budget: tripParams.budget || 1500,
        duration: tripParams.duration || 7,
        preferences: tripParams.preferences || ['culture', 'beach'],
        travelers: tripParams.travelers || 2,
        premium: tripParams.premium || false,
        intensity: tripParams.intensity || 'balanced',
        mobility: tripParams.mobility || 'fixed',
        surprise_me: tripParams.surprise_me || false,
        destination: tripParams.destination || 'benin',
        accommodation: tripParams.accommodation || 'hotel',
        homeLocation: tripParams.homeLocation || ''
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
        message: error.userMessage || "Impossible de communiquer avec le backend (AI)"
      };
    }
  }

  /**
   * Récupérer tous les lieux disponibles depuis Backend
   */
  static async getPlaces() {
    try {
      const response = await aiApi.get('/places');
      
      return {
          success: true,
          data: response.data
      };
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
   * Vérifier le statut
   */
  static async checkStatus() {
    try {
      const response = await aiApi.get('/health');
      
      return {
        success: true,
        status: response.data.status || 'operational',
        message: response.data.message || 'Serveur opérationnel'
      };
    } catch (error) {
      console.error('Erreur statut backend:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Backend indisponible"
      };
    }
  }
}

export default AiService;
