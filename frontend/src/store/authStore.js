import { defineStore } from 'pinia';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('miwa_user')) || null,
    isLoading: false,
    error: null,
  }),

  getters: {
    isAuthenticated: (state) => !!state.user,
    currentUser: (state) => state.user,
  },

  actions: {
    // Méthode simulée pour Firebase Auth en attendant les clés
    async login(email, password) {
      this.isLoading = true;
      this.error = null;
      try {
        // Simuler un appel réseau vers Firebase
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        // Mock User
        const mockUser = {
          uid: 'firebase_mock_id_123',
          email: email,
          displayName: email.split('@')[0],
        };
        
        this.user = mockUser;
        localStorage.setItem('miwa_user', JSON.stringify(mockUser));
        return mockUser;
      } catch (err) {
        this.error = "Identifiants invalides ou erreur de connexion.";
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async register(name, email, password) {
      this.isLoading = true;
      this.error = null;
      try {
        // Simuler un appel réseau vers Firebase/Supabase
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        const mockUser = {
          uid: 'firebase_mock_id_456',
          email: email,
          displayName: name,
        };
        
        this.user = mockUser;
        localStorage.setItem('miwa_user', JSON.stringify(mockUser));
        return mockUser;
      } catch (err) {
        this.error = "Erreur lors de la création du compte.";
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async loginWithGoogle() {
      this.isLoading = true;
      this.error = null;
      try {
        await new Promise(resolve => setTimeout(resolve, 1000));
        const mockUser = {
          uid: 'google_mock_id_789',
          email: 'voyageur@gmail.com',
          displayName: 'Voyageur MiWa',
        };
        this.user = mockUser;
        localStorage.setItem('miwa_user', JSON.stringify(mockUser));
        return mockUser;
      } catch (err) {
        this.error = "Erreur Google Auth.";
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    logout() {
      this.user = null;
      this.error = null;
      localStorage.removeItem('miwa_user');
    }
  }
});
