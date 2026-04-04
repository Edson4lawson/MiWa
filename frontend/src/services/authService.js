import { backendApi } from '../api.js';

/**
 * Service pour l'authentification et la gestion des utilisateurs
 */
class AuthService {
  /**
   * Connexion utilisateur
   */
  static async login(email, password) {
    try {
      const response = await backendApi.post('/auth/login', {
        email,
        password
      });

      if (response.data.success) {
        // Stocker le token et les infos utilisateur
        localStorage.setItem('auth_token', response.data.token);
        localStorage.setItem('user', JSON.stringify(response.data.user));
        
        return {
          success: true,
          user: response.data.user,
          token: response.data.token
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Login échoué'
        };
      }
    } catch (error) {
      console.error('Erreur login:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Erreur de connexion"
      };
    }
  }

  /**
   * Inscription utilisateur
   */
  static async register(userData) {
    try {
      const response = await backendApi.post('/auth/register', userData);

      if (response.data.success) {
        // Stocker le token et les infos utilisateur
        localStorage.setItem('auth_token', response.data.token);
        localStorage.setItem('user', JSON.stringify(response.data.user));
        
        return {
          success: true,
          user: response.data.user,
          token: response.data.token
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Inscription échouée'
        };
      }
    } catch (error) {
      console.error('Erreur inscription:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Erreur d'inscription"
      };
    }
  }

  /**
   * Déconnexion utilisateur
   */
  static logout() {
    localStorage.removeItem('auth_token');
    localStorage.removeItem('user');
    
    // Notifier le backend si nécessaire
    try {
      backendApi.post('/auth/logout');
    } catch (error) {
      console.log('Erreur logout backend:', error);
    }
    
    return { success: true };
  }

  /**
   * Vérifier si l'utilisateur est connecté
   */
  static isAuthenticated() {
    const token = localStorage.getItem('auth_token');
    const user = localStorage.getItem('user');
    
    return !!(token && user);
  }

  /**
   * Récupérer les infos utilisateur actuel
   */
  static getCurrentUser() {
    const userStr = localStorage.getItem('user');
    return userStr ? JSON.parse(userStr) : null;
  }

  /**
   * Récupérer le token d'authentification
   */
  static getToken() {
    return localStorage.getItem('auth_token');
  }

  /**
   * Mettre à jour le profil utilisateur
   */
  static async updateProfile(userData) {
    try {
      const token = this.getToken();
      const response = await backendApi.put('/auth/profile', userData, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });

      if (response.data.success) {
        // Mettre à jour les infos locales
        localStorage.setItem('user', JSON.stringify(response.data.user));
        
        return {
          success: true,
          user: response.data.user
        };
      } else {
        return {
          success: false,
          error: response.data.error || 'Mise à jour échouée'
        };
      }
    } catch (error) {
      console.error('Erreur mise à jour profil:', error);
      return {
        success: false,
        error: error,
        message: error.userMessage || "Erreur de mise à jour"
      };
    }
  }
}

export default AuthService;
