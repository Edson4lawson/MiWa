<template>
  <div class="profile-page">
    <div class="container mx-auto px-4 py-8">
      <!-- Header -->
      <div class="text-center mb-12">
        <h1 class="text-4xl font-bold text-miwa-text-dark mb-4">Mon Profil</h1>
        <p class="text-lg text-miwa-text-muted">Gérez vos informations personnelles</p>
      </div>

      <div class="max-w-4xl mx-auto">
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <!-- Profile Card -->
          <div class="lg:col-span-1">
            <div class="bg-white rounded-xl shadow-lg p-6">
              <div class="text-center">
                <div class="w-20 h-20 bg-gradient-to-r from-miwa-rivera to-miwa-emerald rounded-full mx-auto mb-4 flex items-center justify-center">
                  <span class="text-white text-2xl font-bold">{{ userInitials }}</span>
                </div>
                <h3 class="text-xl font-semibold text-miwa-text-dark mb-2">{{ currentUser?.name || 'Utilisateur' }}</h3>
                <p class="text-miwa-text-muted mb-4">{{ currentUser?.email }}</p>
                <div class="text-sm text-gray-500">
                  Membre depuis {{ formatDate(currentUser?.created_at) }}
                </div>
              </div>

              <!-- Stats -->
              <div class="mt-6 pt-6 border-t border-gray-200">
                <h4 class="font-semibold text-miwa-text-dark mb-4">Mes Statistiques</h4>
                <div class="space-y-3">
                  <div class="flex justify-between">
                    <span class="text-gray-600">Voyages créés</span>
                    <span class="font-semibold">{{ stats.total_trips }}</span>
                  </div>
                  <div class="flex justify-between">
                    <span class="text-gray-600">Jours d'aventure</span>
                    <span class="font-semibold">{{ stats.total_days }}</span>
                  </div>
                  <div class="flex justify-between">
                    <span class="text-gray-600">Budget total</span>
                    <span class="font-semibold">{{ stats.total_spent }}€</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Profile Form -->
          <div class="lg:col-span-2">
            <div class="bg-white rounded-xl shadow-lg p-6">
              <h3 class="text-xl font-semibold text-miwa-text-dark mb-6">Informations personnelles</h3>

              <!-- Loading State -->
              <div v-if="isUpdating" class="text-center py-8">
                <div class="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-miwa-rivera"></div>
                <p class="mt-2 text-miwa-text-muted">Mise à jour en cours...</p>
              </div>

              <!-- Form -->
              <form v-else @submit.prevent="updateProfile" class="space-y-6">
                <!-- Error Message -->
                <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
                  <div class="flex items-center">
                    <svg class="w-5 h-5 text-red-500 mr-3" fill="currentColor" viewBox="0 0 20 20">
                      <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
                    </svg>
                    <span class="text-red-700">{{ error }}</span>
                  </div>
                </div>

                <!-- Success Message -->
                <div v-if="success" class="bg-green-50 border border-green-200 rounded-lg p-4">
                  <div class="flex items-center">
                    <svg class="w-5 h-5 text-green-500 mr-3" fill="currentColor" viewBox="0 0 20 20">
                      <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd" />
                    </svg>
                    <span class="text-green-700">{{ success }}</span>
                  </div>
                </div>

                <!-- Name Field -->
                <div>
                  <label for="name" class="block text-sm font-medium text-gray-700 mb-2">
                    Nom complet
                  </label>
                  <input
                    id="name"
                    type="text"
                    v-model="form.name"
                    class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-miwa-rivera focus:border-transparent"
                    placeholder="Votre nom"
                  />
                </div>

                <!-- Email Field -->
                <div>
                  <label for="email" class="block text-sm font-medium text-gray-700 mb-2">
                    Adresse email
                  </label>
                  <input
                    id="email"
                    type="email"
                    v-model="form.email"
                    class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-miwa-rivera focus:border-transparent"
                    placeholder="votre@email.com"
                  />
                </div>

                <!-- Password Fields -->
                <div>
                  <label for="password" class="block text-sm font-medium text-gray-700 mb-2">
                    Nouveau mot de passe (laissez vide pour ne pas changer)
                  </label>
                  <input
                    id="password"
                    type="password"
                    v-model="form.password"
                    class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-miwa-rivera focus:border-transparent"
                    placeholder="••••••••"
                  />
                </div>

                <div>
                  <label for="password_confirmation" class="block text-sm font-medium text-gray-700 mb-2">
                    Confirmer le mot de passe
                  </label>
                  <input
                    id="password_confirmation"
                    type="password"
                    v-model="form.password_confirmation"
                    class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-miwa-rivera focus:border-transparent"
                    placeholder="••••••••"
                  />
                </div>

                <!-- Submit Button -->
                <div class="flex justify-end">
                  <button
                    type="submit"
                    :disabled="!hasChanges || isUpdating"
                    class="px-6 py-3 bg-gradient-to-r from-miwa-rivera to-miwa-emerald text-white rounded-lg hover:shadow-lg transition-shadow disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    <span v-if="!isUpdating">
                      <svg class="w-5 h-5 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
                      </svg>
                      Mettre à jour
                    </span>
                    <span v-else>
                      <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                      </svg>
                      Mise à jour...
                    </span>
                  </button>
                </div>
              </form>
            </div>

            <!-- Logout Button -->
            <div class="bg-white rounded-xl shadow-lg p-6 mt-8">
              <div class="flex items-center justify-between">
                <div>
                  <h3 class="text-lg font-semibold text-miwa-text-dark">Déconnexion</h3>
                  <p class="text-sm text-miwa-text-muted">Vous déconnectera de toutes les sessions</p>
                </div>
                <button
                  @click="logout"
                  class="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors"
                >
                  <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
                  </svg>
                  Se déconnecter
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useAuthStore } from '../store/authStore.js';
import { useTripStore } from '../store/tripStore.js';

const router = useRouter();
const authStore = useAuthStore();
const tripStore = useTripStore();

const form = ref({
  name: '',
  email: '',
  password: '',
  password_confirmation: ''
});

const isUpdating = ref(false);
const error = ref('');
const success = ref('');
const stats = ref({
  total_trips: 0,
  total_days: 0,
  total_spent: 0
});

const currentUser = computed(() => authStore.currentUser);
const userInitials = computed(() => {
  const name = currentUser.value?.name || '';
  return name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2);
});

const hasChanges = computed(() => {
  return (
    form.value.name !== currentUser.value?.name ||
    form.value.email !== currentUser.value?.email ||
    form.value.password !== ''
  );
});

onMounted(async () => {
  if (!authStore.isAuthenticated) {
    router.push('/login');
    return;
  }

  // Initialize form with current user data
  form.value.name = currentUser.value?.name || '';
  form.value.email = currentUser.value?.email || '';

  // Load user stats
  await loadUserStats();
});

const loadUserStats = async () => {
  try {
    const userTrips = await tripStore.loadUserTrips();
    if (userTrips) {
      stats.value = {
        total_trips: userTrips.length,
        total_days: userTrips.reduce((sum, trip) => sum + (trip.duration || 0), 0),
        total_spent: userTrips.reduce((sum, trip) => sum + (trip.total_cost || 0), 0)
      };
    }
  } catch (err) {
    console.error('Erreur loadUserStats:', err);
  }
};

const updateProfile = async () => {
  try {
    isUpdating.value = true;
    error.value = '';
    success.value = '';

    // Validate passwords match if provided
    if (form.value.password && form.value.password !== form.value.password_confirmation) {
      error.value = 'Les mots de passe ne correspondent pas';
      return;
    }

    const updateData = {
      name: form.value.name,
      email: form.value.email
    };

    // Add password only if provided
    if (form.value.password) {
      updateData.password = form.value.password;
      updateData.password_confirmation = form.value.password_confirmation;
    }

    await authStore.updateProfile(updateData);
    
    success.value = 'Profil mis à jour avec succès';
    
    // Clear password fields
    form.value.password = '';
    form.value.password_confirmation = '';
    
    // Clear success message after 3 seconds
    setTimeout(() => {
      success.value = '';
    }, 3000);

  } catch (err) {
    error.value = err.message || 'Erreur lors de la mise à jour du profil';
  } finally {
    isUpdating.value = false;
  }
};

const logout = async () => {
  try {
    await authStore.logout();
    router.push('/');
  } catch (err) {
    console.error('Erreur logout:', err);
    // Force logout even if error
    router.push('/');
  }
};

const formatDate = (dateString) => {
  if (!dateString) return '';
  const date = new Date(dateString);
  return date.toLocaleDateString('fr-FR', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  });
};
</script>

<style scoped>
.profile-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}
</style>
