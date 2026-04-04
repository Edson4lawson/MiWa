<template>
  <div class="my-trips-page">
    <div class="container mx-auto px-4 py-8">
      <!-- Header -->
      <div class="text-center mb-12">
        <h1 class="text-4xl font-bold text-miwa-text-dark mb-4">Mes Voyages MiWa</h1>
        <p class="text-lg text-miwa-text-muted">Retrouvez tous vos itinéraires personnalisés</p>
      </div>

      <!-- Stats Overview -->
      <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
        <div class="bg-gradient-to-r from-miwa-rivera to-miwa-emerald rounded-xl p-6 text-white shadow-lg">
          <div class="text-3xl font-bold mb-2">{{ stats.total_trips }}</div>
          <div class="text-sm opacity-90">Voyages créés</div>
        </div>
        <div class="bg-gradient-to-r from-miwa-emerald to-miwa-rivera rounded-xl p-6 text-white shadow-lg">
          <div class="text-3xl font-bold mb-2">{{ stats.total_days }}</div>
          <div class="text-sm opacity-90">Jours d'aventure</div>
        </div>
        <div class="bg-gradient-to-r from-miwa-rivera to-miwa-emerald rounded-xl p-6 text-white shadow-lg">
          <div class="text-3xl font-bold mb-2">{{ stats.total_spent }}€</div>
          <div class="text-sm opacity-90">Budget total</div>
        </div>
        <div class="bg-gradient-to-r from-miwa-emerald to-miwa-rivera rounded-xl p-6 text-white shadow-lg">
          <div class="text-3xl font-bold mb-2">{{ stats.average_trip_cost }}€</div>
          <div class="text-sm opacity-90">Coût moyen</div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="isLoading" class="text-center py-12">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-miwa-rivera"></div>
        <p class="mt-4 text-miwa-text-muted">Chargement de vos voyages...</p>
      </div>

      <!-- Error State -->
      <div v-if="error" class="bg-red-50 border border-red-200 rounded-xl p-6 mb-8">
        <div class="flex items-center">
          <svg class="w-5 h-5 text-red-500 mr-3" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
          </svg>
          <span class="text-red-700">{{ error }}</span>
        </div>
      </div>

      <!-- Trips List -->
      <div v-if="trips.length > 0" class="space-y-6">
        <div v-for="trip in trips" :key="trip.id" class="bg-white rounded-xl shadow-lg overflow-hidden hover:shadow-xl transition-shadow duration-300">
          <div class="p-6">
            <div class="flex flex-col md:flex-row md:items-center md:justify-between mb-4">
              <div>
                <h3 class="text-2xl font-bold text-miwa-text-dark mb-2">{{ trip.title }}</h3>
                <div class="flex flex-wrap gap-4 text-sm text-miwa-text-muted">
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
                    </svg>
                    {{ trip.duration }} jours
                  </span>
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2zm0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                    </svg>
                    {{ trip.total_cost }}€
                  </span>
                  <span class="flex items-center">
                    <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"></path>
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"></path>
                    </svg>
                    {{ trip.cities.join(', ') }}
                  </span>
                </div>
              </div>
              <div class="flex gap-2">
                <span class="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-medium">
                  {{ trip.status === 'active' ? 'Actif' : trip.status }}
                </span>
                <span v-if="trip.is_shared" class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-medium">
                  Partagé
                </span>
              </div>
            </div>

            <!-- Actions -->
            <div class="flex flex-wrap gap-3">
              <button 
                @click="viewTrip(trip.id)"
                class="px-4 py-2 bg-miwa-rivera text-white rounded-lg hover:bg-miwa-rivera/90 transition-colors"
              >
                <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path>
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"></path>
                </svg>
                Voir
              </button>
              
              <button 
                @click="editTrip(trip.id)"
                class="px-4 py-2 bg-miwa-emerald text-white rounded-lg hover:bg-miwa-emerald/90 transition-colors"
              >
                <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
                </svg>
                Modifier
              </button>
              
              <button 
                @click="exportToPdf(trip.id)"
                class="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition-colors"
              >
                <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                </svg>
                PDF
              </button>
              
              <button 
                @click="shareTrip(trip.id)"
                class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
              >
                <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m9.032 4.026a9.001 9.001 0 01-7.432 0m9.032-4.026A9.001 9.001 0 0112 3c-4.474 0-8.268 2.943-9.543 7a9.001 9.001 0 009.543 7z"></path>
                </svg>
                Partager
              </button>
              
              <button 
                @click="deleteTrip(trip.id)"
                class="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors"
              >
                <svg class="w-4 h-4 inline mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
                </svg>
                Supprimer
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-if="!isLoading && trips.length === 0" class="text-center py-16">
        <div class="w-24 h-24 bg-gray-100 rounded-full mx-auto mb-6 flex items-center justify-center">
          <svg class="w-12 h-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 20l-5.447-2.724A1 1 0 013 16.382V5.618a1 1 0 011.447-.894L9 7m0 13l6-3m-6 3V7m6 10l4.553 2.276A1 1 0 0021 18.382V7.618a1 1 0 00-.553-.894L15 4m0 13V4m0 0L9 7"></path>
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-miwa-text-dark mb-2">Aucun voyage créé</h3>
        <p class="text-miwa-text-muted mb-6">Commencez par créer votre premier itinéraire personnalisé</p>
        <router-link 
          to="/experience" 
          class="inline-flex items-center px-6 py-3 bg-gradient-to-r from-miwa-rivera to-miwa-emerald text-white rounded-lg hover:shadow-lg transition-shadow"
        >
          <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path>
          </svg>
          Créer mon premier voyage
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useTripStore } from '../store/tripStore.js';
import { useAuthStore } from '../store/authStore.js';

const router = useRouter();
const tripStore = useTripStore();
const authStore = useAuthStore();

const trips = ref([]);
const stats = ref({
  total_trips: 0,
  total_days: 0,
  total_spent: 0,
  average_trip_cost: 0
});
const isLoading = ref(true);
const error = ref('');

onMounted(async () => {
  await loadTrips();
});

const loadTrips = async () => {
  try {
    isLoading.value = true;
    error.value = '';
    
    const result = await tripStore.loadUserTrips();
    
    if (result) {
      trips.value = result;
      calculateStats();
    }
  } catch (err) {
    error.value = err.message || 'Erreur lors du chargement des voyages';
    console.error('Erreur loadTrips:', err);
  } finally {
    isLoading.value = false;
  }
};

const calculateStats = () => {
  stats.value = {
    total_trips: trips.value.length,
    total_days: trips.value.reduce((sum, trip) => sum + (trip.duration || 0), 0),
    total_spent: trips.value.reduce((sum, trip) => sum + (trip.total_cost || 0), 0),
    average_trip_cost: trips.value.length > 0 
      ? Math.round(trips.value.reduce((sum, trip) => sum + (trip.total_cost || 0), 0) / trips.value.length)
      : 0
  };
};

const viewTrip = (tripId) => {
  router.push(`/planning/${tripId}`);
};

const editTrip = (tripId) => {
  router.push(`/planning/${tripId}/edit`);
};

const exportToPdf = async (tripId) => {
  try {
    const result = await tripStore.exportToPdf(tripId);
    if (result.success) {
      // Le téléchargement est géré automatiquement
    } else {
      error.value = result.message || 'Erreur lors de l\'export PDF';
    }
  } catch (err) {
    error.value = err.message || 'Erreur lors de l\'export PDF';
  }
};

const shareTrip = async (tripId) => {
  try {
    // Implémenter le partage
    console.log('Partager le voyage:', tripId);
  } catch (err) {
    error.value = err.message || 'Erreur lors du partage';
  }
};

const deleteTrip = async (tripId) => {
  if (!confirm('Êtes-vous sûr de vouloir supprimer ce voyage ?')) {
    return;
  }
  
  try {
    const result = await tripStore.deleteTrip(tripId);
    if (result.success) {
      // Recharger la liste
      await loadTrips();
    } else {
      error.value = result.message || 'Erreur lors de la suppression';
    }
  } catch (err) {
    error.value = err.message || 'Erreur lors de la suppression';
  }
};
</script>

<style scoped>
.my-trips-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}
</style>
