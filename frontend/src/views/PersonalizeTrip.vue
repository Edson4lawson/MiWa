<template>
  <div class="personalize-trip-page">
    <!-- Hero Section -->
    <section class="hero-section">
      <div class="hero-content" data-aos="fade-up">
        <h1 class="text-gradient">Personnalisez votre voyage</h1>
        <p class="hero-desc">Créez une expérience unique qui vous ressemble</p>
        
        <!-- Adventure Type Selection -->
        <div class="adventure-selection">
          <h2>Quel type d'aventure vous inspire ?</h2>
          <div class="adventure-grid">
            <div 
              v-for="adventure in adventureTypes" 
              :key="adventure.id"
              class="adventure-card"
              :class="{ selected: selectedAdventure === adventure.id }"
              @click="selectAdventure(adventure.id)"
            >
              <div class="adventure-icon">{{ adventure.icon }}</div>
              <h3>{{ adventure.title }}</h3>
              <p>{{ adventure.description }}</p>
            </div>
          </div>
        </div>

        <!-- Ambiance Selection -->
        <div class="ambiance-selection">
          <h2>Quelle ambiance recherchez-vous ?</h2>
          <div class="ambiance-grid">
            <div 
              v-for="ambiance in ambianceTypes" 
              :key="ambiance.id"
              class="ambiance-card"
              :class="{ selected: selectedAmbiance === ambiance.id }"
              @click="selectAmbiance(ambiance.id)"
            >
              <div class="ambiance-icon">{{ ambiance.icon }}</div>
              <h3>{{ ambiance.title }}</h3>
              <p>{{ ambiance.description }}</p>
            </div>
          </div>
        </div>

        <!-- Activities Selection -->
        <div class="activities-selection">
          <h2>Quelles activités vous intéressent ?</h2>
          <div class="activities-grid">
            <div 
              v-for="activity in activities" 
              :key="activity.value"
              class="activity-card"
              :class="{ selected: selectedActivities.includes(activity.value) }"
              @click="toggleActivity(activity.value)"
            >
              <div class="activity-icon">{{ activity.icon }}</div>
              <span>{{ activity.label }}</span>
            </div>
          </div>
        </div>

        <!-- Rhythm Selection -->
        <div class="rhythm-selection">
          <h2>Quel rythme de voyage ?</h2>
          <div class="rhythm-options">
            <div 
              v-for="rhythm in rhythms" 
              :key="rhythm.id"
              class="rhythm-card"
              :class="{ selected: selectedRhythm === rhythm.id }"
              @click="selectRhythm(rhythm.id)"
            >
              <div class="rhythm-icon">{{ rhythm.icon }}</div>
              <h3>{{ rhythm.name }}</h3>
              <p>{{ rhythm.description }}</p>
            </div>
          </div>
        </div>

        <!-- Actions -->
        <div class="actions">
          <button @click="previousStep" class="btn-secondary">Retour</button>
          <button 
            @click="nextStep" 
            class="btn-premium"
            :disabled="!canProceed || isGenerating"
          >
            <span v-if="!isGenerating">Générer l'itinéraire ✨</span>
            <span v-else>Génération en cours...</span>
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useTripStore } from '../store/tripStore';

const router = useRouter();
const tripStore = useTripStore();

const selectedAdventure = ref('');
const selectedAmbiance = ref('');
const selectedActivities = ref([]);
const selectedRhythm = ref('');
const isGenerating = ref(false);

const adventureTypes = [
  { id: 'cultural', title: 'Découverte Culturelle', description: 'Explorez l\'histoire et les traditions du Bénin', icon: '🏛️' },
  { id: 'nature', title: 'Aventure Nature', description: 'Randonnées, faune et paysages spectaculaires', icon: '🌿' },
  { id: 'beach', title: 'Détente Tropicale', description: 'Plages paradisiaques et farniente', icon: '🏖️' }
];

const ambianceTypes = [
  { id: 'luxury', title: 'Luxueux', description: 'Expériences premium et confort absolu', icon: '💎' },
  { id: 'authentic', title: 'Authentique', description: 'Immersion culturelle et expériences locales', icon: '🏺' },
  { id: 'adventurous', title: 'Aventureux', description: 'Sortir des sentiers battus', icon: '🗺️' }
];

const activities = [
  { value: 'culture', icon: '🏛️', label: 'Culture & Histoire' },
  { value: 'nature', icon: '🌿', label: 'Nature & Randonnée' },
  { value: 'beach', icon: '🏖️', label: 'Plage & Baignade' },
  { value: 'food', icon: '🍲', label: 'Cuisine Locale' },
  { value: 'music', icon: '🥁', label: 'Musique & Danse' },
  { value: 'crafts', icon: '🎨', label: 'Artisanat' },
  { value: 'photography', icon: '📸', label: 'Photographie' },
  { value: 'relaxation', icon: '😌', label: 'Détente & Spa' }
];

const rhythms = [
  { id: 'relaxed', name: 'Détendu', description: 'Prenez votre temps, profitez de chaque instant', icon: '😌' },
  { id: 'balanced', name: 'Équilibré', description: 'Un bon mélange d\'activités et de temps libre', icon: '🙂' },
  { id: 'intensive', name: 'Intensif', description: 'Maximum d\'activités et d\'expériences', icon: '🚀' }
];

const canProceed = computed(() => {
  let count = 0;
  if (selectedAdventure.value) count++;
  if (selectedAmbiance.value) count++;
  if (selectedActivities.value.length > 0) count++;
  if (selectedRhythm.value) count++;
  return count >= 1;
});

const selectAdventure = (id) => { selectedAdventure.value = id; };
const selectAmbiance = (id) => { selectedAmbiance.value = id; };
const selectRhythm = (id) => { selectedRhythm.value = id; };
const toggleActivity = (value) => {
  const index = selectedActivities.value.indexOf(value);
  if (index > -1) selectedActivities.value.splice(index, 1);
  else selectedActivities.value.push(value);
};

const previousStep = () => { router.push('/planning'); };

const nextStep = async () => {
  if (canProceed.value) {
    isGenerating.value = true;
    try {
      const allPrefs = [
        ...selectedActivities.value,
        selectedAdventure.value,
        selectedAmbiance.value
      ].filter(Boolean);

      tripStore.setTripParams({
        preferences: allPrefs,
        intensity: selectedRhythm.value || 'balanced',
        premium: selectedAmbiance.value === 'luxury'
      });

      await tripStore.generatePlan();
      router.push('/planning');
    } catch (error) {
      alert("Erreur lors de la régénération : " + error.message);
    } finally {
      isGenerating.value = false;
    }
  }
};

onMounted(() => {
  // Pre-fill if store has data
  if (tripStore.tripParams.intensity) selectedRhythm.value = tripStore.tripParams.intensity;
});
</script>

<style scoped>
.personalize-trip-page {
  min-height: 100vh;
  background-image: url('../assets/backgroundImg.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  position: relative;
}

.personalize-trip-page::before {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.65);
  z-index: 0;
}

.hero-section {
  position: relative;
  z-index: 1;
  padding: 120px 20px 60px;
  max-width: 1200px;
  margin: 0 auto;
}

.hero-content { text-align: center; }

.hero-content h1 {
  font-size: clamp(2.5rem, 6vw, 4rem);
  margin-bottom: 20px;
  color: white;
  font-weight: 800;
}

.hero-desc {
  font-size: 1.25rem;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 60px;
}

.adventure-selection h2,
.ambiance-selection h2,
.activities-selection h2,
.rhythm-selection h2 {
  font-size: 1.8rem;
  margin-bottom: 30px;
  color: white;
  font-weight: 700;
}

.adventure-grid,
.ambiance-grid,
.rhythm-options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}

.adventure-card,
.ambiance-card,
.rhythm-card,
.activity-card {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 24px;
  padding: 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  color: white;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
}

.adventure-card:hover,
.ambiance-card:hover,
.rhythm-card:hover,
.activity-card:hover {
  transform: translateY(-5px);
  background: rgba(255, 255, 255, 0.15);
}

.adventure-card.selected,
.ambiance-card.selected,
.rhythm-card.selected,
.activity-card.selected {
  border-color: var(--miwa-rivera);
  background: rgba(217, 131, 36, 0.15);
}

.adventure-card p,
.ambiance-card p,
.rhythm-card p {
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.9rem;
}

.adventure-icon,
.ambiance-icon,
.rhythm-icon {
  font-size: 3rem;
  margin-bottom: 15px;
}

.activities-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
  margin-bottom: 40px;
}

.activity-card {
  padding: 20px;
}

.activity-icon {
  font-size: 2rem;
  margin-bottom: 10px;
}

.actions {
  display: flex;
  gap: 20px;
  justify-content: center;
  margin-top: 60px;
}

.btn-secondary {
  padding: 15px 35px;
  border-radius: 50px;
  border: 2px solid rgba(255,255,255,0.3);
  background: transparent;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: rgba(255,255,255,0.1);
  border-color: white;
}

.btn-premium {
  padding: 15px 45px;
  border-radius: 50px;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  color: white;
  border: none;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(217, 131, 36, 0.3);
}

.btn-premium:hover:not(:disabled) {
  transform: translateY(-3px);
  box-shadow: 0 12px 35px rgba(217, 131, 36, 0.5);
}

.btn-premium:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .activities-grid { grid-template-columns: repeat(2, 1fr); }
  .actions { flex-direction: column; align-items: center; }
  .btn-secondary, .btn-premium { width: 100%; max-width: 300px; }
}
</style>
