import { defineStore } from 'pinia';
import api from '../api';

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
    },
    // Résultat généré par l'IA
    generatedPlan: null,
    // État de chargement
    isLoading: false,
    error: null,
  }),

  getters: {
    hasPlan: (state) => !!state.generatedPlan && !!state.generatedPlan.summary,
    summary: (state) => state.generatedPlan?.summary || {},
    days: (state) => state.generatedPlan?.days || [],
    budgetBreakdown: (state) => state.generatedPlan?.budget_breakdown || state.generatedPlan?.budget_allocation || {},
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
        const payload = {
          budget: Number(this.tripParams.budget),
          duration: Number(this.tripParams.duration),
          preferences: this.tripParams.preferences,
          travelers: Number(this.tripParams.travelers),
          premium: Boolean(this.tripParams.premium),
          intensity: this.tripParams.intensity,
          mobility: this.tripParams.mobility || 'fixed',
        };

        const response = await api.post('/plan', payload);
        this.generatedPlan = response.data;

        // Persister en localStorage comme backup
        localStorage.setItem('lastGeneratedPlan', JSON.stringify(response.data));
        localStorage.setItem('lastTripParams', JSON.stringify(this.tripParams));

        return response.data;
      } catch (err) {
        this.error = err.userMessage || err.response?.data?.error || 'Erreur lors de la génération du plan.';
        throw err;
      } finally {
        this.isLoading = false;
      }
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
      localStorage.removeItem('lastGeneratedPlan');
    },
  },
});
