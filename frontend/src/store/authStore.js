import { defineStore } from 'pinia';
import AuthService from '../services/authService.js';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: AuthService.getCurrentUser() || null,
    token: AuthService.getToken() || null,
    isLoading: false,
    error: null,
  }),

  getters: {
    isAuthenticated: (state) => !!state.user && !!state.token,
    currentUser: (state) => state.user,
    userDisplayName: (state) => state.user?.name || state.user?.email?.split('@')[0] || 'Utilisateur',
  },

  actions: {
    async login(email, password) {
      this.isLoading = true;
      this.error = null;
      
      try {
        const result = await AuthService.login(email, password);
        
        if (result.success) {
          this.user = result.user;
          this.token = result.token;
          return result.user;
        } else {
          this.error = result.error || 'Identifiants invalides';
          throw new Error(this.error);
        }
      } catch (err) {
        this.error = err.message || 'Erreur de connexion';
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async register(name, email, password) {
      this.isLoading = true;
      this.error = null;
      
      try {
        const result = await AuthService.register({
          name,
          email,
          password,
          password_confirmation: password
        });
        
        if (result.success) {
          this.user = result.user;
          this.token = result.token;
          return result.user;
        } else {
          this.error = result.error || 'Erreur lors de la création du compte';
          throw new Error(this.error);
        }
      } catch (err) {
        this.error = err.message || 'Erreur d\'inscription';
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async loginWithGoogle() {
      this.isLoading = true;
      this.error = null;
      
      try {
        // Pour le moment, on utilise une version mockée en attendant l'implémentation OAuth
        const mockResult = await AuthService.register({
          name: 'Voyageur MiWa',
          email: 'voyageur@gmail.com',
          password: 'google_oauth_temp',
          password_confirmation: 'google_oauth_temp'
        });
        
        if (mockResult.success) {
          this.user = mockResult.user;
          this.token = mockResult.token;
          return mockResult.user;
        } else {
          this.error = mockResult.error || 'Erreur Google Auth';
          throw new Error(this.error);
        }
      } catch (err) {
        this.error = err.message || 'Erreur Google Auth';
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    async updateProfile(userData) {
      this.isLoading = true;
      this.error = null;
      
      try {
        const result = await AuthService.updateProfile(userData);
        
        if (result.success) {
          this.user = result.user;
          return result.user;
        } else {
          this.error = result.error || 'Erreur de mise à jour';
          throw new Error(this.error);
        }
      } catch (err) {
        this.error = err.message || 'Erreur de mise à jour du profil';
        throw err;
      } finally {
        this.isLoading = false;
      }
    },

    logout() {
      try {
        AuthService.logout();
      } catch (err) {
        console.log('Erreur logout backend:', err);
      }
      
      this.user = null;
      this.token = null;
      this.error = null;
    },

    // Vérifier si le token est encore valide
    async checkAuth() {
      if (!this.token) {
        return false;
      }
      
      try {
        // On pourrait implémenter une vérification de token ici
        // Pour l'instant, on considère que le token est valide s'il existe
        return this.isAuthenticated;
      } catch (err) {
        this.logout();
        return false;
      }
    },

    // Initialiser le store au chargement de l'app
    init() {
      this.user = AuthService.getCurrentUser();
      this.token = AuthService.getToken();
    }
  }
});
