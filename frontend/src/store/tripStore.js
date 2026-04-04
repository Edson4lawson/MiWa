import { defineStore } from 'pinia';
import AiService from '../services/aiService.js';
import TripService from '../services/tripService.js';

export const useTripStore = defineStore('trip', {
  state: () => ({
    // Préférences saisies par l'utilisateur
    tripParams: {
      destination: 'benin',
      duration: 7,
      budget: 1500,
      travelers: 2,
      preferences: [],
      premium: false,
      intensity: 'balanced',
      mobility: 'fixed',
      surprise_me: false,
    },
    // Résultat généré par l'IA
    generatedPlan: null,
    // État de chargement
    isLoading: false,
    error: null,
    // Itinéraires sauvegardés
    savedTrips: [],
    // Itinéraire courant
    currentTrip: null,
  }),

  getters: {
    hasPlan: (state) => !!state.generatedPlan && !!state.generatedPlan.summary,
    summary: (state) => state.generatedPlan?.summary || {},
    days: (state) => state.generatedPlan?.days || [],
    budgetBreakdown: (state) => state.generatedPlan?.budget_breakdown || {},
    totalCost: (state) => state.generatedPlan?.summary?.estimated_cost || 0,
    totalActivities: (state) => state.generatedPlan?.summary?.total_activities || 0,
    placesUsed: (state) => state.generatedPlan?.summary?.places_used || 0,
  },

  actions: {
    setTripParams(params) {
      this.tripParams = { ...this.tripParams, ...params };
    },

    async generatePlan() {
      this.isLoading = true;
      this.error = null;
      this.generatedPlan = null;

      try {
        // Utiliser le vrai service IA
        const result = await AiService.generateItinerary(this.tripParams);
        
        if (result.success) {
          this.generatedPlan = result.data;
          
          // Persister
          this.saveToStorage();
          
          return result.data;
        } else {
          this.error = result.message || 'Erreur lors de la génération';
          throw new Error(this.error);
        }
      } catch (err) {
        this.error = err.userMessage || err.message || 'Erreur lors de la génération du plan.';
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async saveItinerary(title = null) {
      if (!this.generatedPlan) {
        throw new Error('Aucun itinéraire à sauvegarder');
      }

      try {
        const tripData = {
          title: title || `Voyage MiWa - ${this.tripParams.duration} jours`,
          summary: this.generatedPlan.summary,
          days: this.generatedPlan.days,
          budget_breakdown: this.generatedPlan.budget_breakdown,
          preferences: this.tripParams.preferences,
          trip_params: this.tripParams
        };

        const result = await TripService.saveItinerary(tripData);
        
        if (result.success) {
          this.currentTrip = result.trip;
          // Ajouter à la liste des voyages sauvegardés
          this.savedTrips.unshift(result.trip);
          
          return result;
        } else {
          throw new Error(result.error || 'Sauvegarde échouée');
        }
      } catch (err) {
        this.error = err.message || 'Erreur lors de la sauvegarde';
        throw err;
      }
    },

    async loadUserTrips() {
      try {
        const result = await TripService.getUserTrips();
        
        if (result.success) {
          this.savedTrips = result.trips;
          return result.trips;
        } else {
          throw new Error(result.error || 'Chargement échoué');
        }
      } catch (err) {
        this.error = err.message || 'Erreur lors du chargement';
        throw err;
      }
    },

    async loadTrip(tripId) {
      try {
        const result = await TripService.getTrip(tripId);
        
        if (result.success) {
          this.currentTrip = result.trip;
          this.generatedPlan = {
            summary: result.trip.summary,
            days: result.trip.days,
            budget_breakdown: result.trip.budget_breakdown
          };
          
          return result.trip;
        } else {
          throw new Error(result.error || 'Chargement échoué');
        }
      } catch (err) {
        this.error = err.message || 'Erreur lors du chargement';
        throw err;
      }
    },

    async deleteTrip(tripId) {
      try {
        const result = await TripService.deleteTrip(tripId);
        
        if (result.success) {
          // Retirer de la liste
          this.savedTrips = this.savedTrips.filter(trip => trip.id !== tripId);
          
          // Si c'était le voyage courant, le réinitialiser
          if (this.currentTrip && this.currentTrip.id === tripId) {
            this.currentTrip = null;
            this.generatedPlan = null;
          }
          
          return result;
        } else {
          throw new Error(result.error || 'Suppression échouée');
        }
      } catch (err) {
        this.error = err.message || 'Erreur lors de la suppression';
        throw err;
      }
    },

    async exportToPdf(tripId = null) {
      const targetTripId = tripId || (this.currentTrip ? this.currentTrip.id : null);
      
      if (!targetTripId) {
        throw new Error('Aucun voyage à exporter');
      }

      try {
        const result = await TripService.exportToPdf(targetTripId);
        return result;
      } catch (err) {
        this.error = err.message || 'Erreur lors de l\'export PDF';
        throw err;
      }
    },

    saveToStorage() {
      localStorage.setItem('lastGeneratedPlan', JSON.stringify(this.generatedPlan));
      localStorage.setItem('lastTripParams', JSON.stringify(this.tripParams));
    },

    // Restaurer depuis localStorage si page rechargée
    restoreFromStorage() {
      if (!this.generatedPlan) {
        const saved = localStorage.getItem('lastGeneratedPlan');
        const params = localStorage.getItem('lastTripParams');
        if (saved) this.generatedPlan = JSON.parse(saved);
        if (params) this.tripParams = JSON.parse(params);
      }
    },

    clearPlan() {
      this.generatedPlan = null;
      this.error = null;
      this.currentTrip = null;
      this.tripParams = {
        destination: 'benin',
        duration: 7,
        budget: 1500,
        travelers: 2,
        preferences: [],
        premium: false,
        intensity: 'balanced',
        mobility: 'fixed',
        surprise_me: false,
      };
      localStorage.removeItem('lastGeneratedPlan');
      localStorage.removeItem('lastTripParams');
    },

    // Vérifier le statut de l'IA
    async checkAiStatus() {
      try {
        const result = await AiService.checkStatus();
        return result;
      } catch (err) {
        console.error('Erreur statut IA:', err);
        return { success: false, error: err };
      }
    },
  },
});
