import { backendApi } from '../api.js';
import { aiApi } from '../api.js';

/**
 * Service pour la gestion des itinéraires et voyages
 */
class TripService {
  /**
   * Sauvegarder un itinéraire généré par l'IA
   */
  static async saveItinerary(itineraryData) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.post('/trips', {
        title: itineraryData.title || 'Mon voyage MiWa',
        summary: itineraryData.summary,
        days: itineraryData.days,
        budget_breakdown: itineraryData.budget_breakdown,
        preferences: itineraryData.preferences
      }, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          trip: response.data.trip,
          message: 'Itinéraire sauvegardé avec succès'
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Sauvegarde échouée'
        };
      }
    } catch (error) {
      console.error('Erreur sauvegarde itinéraire:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de sauvegarder l'itinéraire"
      };
    }
  }

  /**
   * Récupérer tous les itinéraires de l'utilisateur
   */
  static async getUserTrips() {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.get('/trips', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          trips: response.data.trips
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Récupération échouée'
        };
      }
    } catch (error) {
      console.error('Erreur récupération itinéraires:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de récupérer vos itinéraires"
      };
    }
  }

  /**
   * Récupérer un itinéraire spécifique
   */
  static async getTrip(tripId) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.get(`/trips/${tripId}`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          trip: response.data.trip
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Itinéraire introuvable'
        };
      }
    } catch (error) {
      console.error('Erreur récupération itinéraire:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de récupérer l'itinéraire"
      };
    }
  }

  /**
   * Mettre à jour un itinéraire
   */
  static async updateTrip(tripId, updateData) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.put(`/trips/${tripId}`, updateData, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          trip: response.data.trip,
          message: 'Itinéraire mis à jour avec succès'
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Mise à jour échouée'
        };
      }
    } catch (error) {
      console.error('Erreur mise à jour itinéraire:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de mettre à jour l'itinéraire"
      };
    }
  }

  /**
   * Supprimer un itinéraire
   */
  static async deleteTrip(tripId) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.delete(`/trips/${tripId}`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          message: 'Itinéraire supprimé avec succès'
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Suppression échouée'
        };
      }
    } catch (error) {
      console.error('Erreur suppression itinéraire:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de supprimer l'itinéraire"
      };
    }
  }

  /**
   * Exporter un itinéraire en PDF
   */
  static async exportToPdf(tripId) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.get(`/trips/${tripId}/export/pdf`, {
        headers: {
          'Authorization': `Bearer ${token}`
        },
        responseType: 'blob' // Important pour les fichiers binaires
      });

      if (response.status === 200) {
        // Créer un lien de téléchargement
        const blob = new Blob([response.data], { type: 'application/pdf' });
        const url = window.URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `miwa-itineraire-${tripId}.pdf`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        window.URL.revokeObjectURL(url);

        return {
          success: true,
          message: 'PDF téléchargé avec succès'
        };
      } else {
        return {
          success: false,
          error: 'Échec de la génération PDF'
        };
      }
    } catch (error) {
      console.error('Erreur export PDF:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de générer le PDF"
      };
    }
  }

  /**
   * Partager un itinéraire
   */
  static async shareTrip(tripId, shareData) {
    try {
      const token = localStorage.getItem('auth_token');
      
      const response = await backendApi.post(`/trips/${tripId}/share`, shareData, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        return {
          success: true,
          shareUrl: response.data.share_url,
          message: 'Itinéraire partagé avec succès'
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Partage échoué'
        };
      }
    } catch (error) {
      console.error('Erreur partage itinéraire:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Impossible de partager l'itinéraire"
      };
    }
  }
}

export default TripService;
