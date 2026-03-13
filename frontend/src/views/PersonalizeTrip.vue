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
          <button @click="previousStep" class="btn-secondary">Précédent</button>
          <button 
            @click="nextStep" 
            class="btn-premium"
            :disabled="!canProceed"
          >
            Continuer
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const selectedAdventure = ref('');
const selectedAmbiance = ref('');
const selectedActivities = ref([]);
const selectedRhythm = ref('');

const adventureTypes = [
  {
    id: 'cultural',
    title: 'Découverte Culturelle',
    description: 'Explorez l\'histoire et les traditions du Bénin',
    icon: '🏛️'
  },
  {
    id: 'nature',
    title: 'Aventure Nature',
    description: 'Randonnées, faune et paysages spectaculaires',
    icon: '🌿'
  },
  {
    id: 'beach',
    title: 'Détente Tropicale',
    description: 'Plages paradisiaques et farniente',
    icon: '🏖️'
  }
];

const ambianceTypes = [
  {
    id: 'luxury',
    title: 'Luxueux',
    description: 'Expériences premium et confort absolu',
    icon: '💎'
  },
  {
    id: 'authentic',
    title: 'Authentique',
    description: 'Immersion culturelle et expériences locales',
    icon: '🏺'
  },
  {
    id: 'adventurous',
    title: 'Aventureux',
    description: 'Sortir des sentiers battus',
    icon: '🗺️'
  }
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
  {
    id: 'relaxed',
    name: 'Détendu',
    description: 'Prenez votre temps, profitez de chaque instant',
    icon: '😌'
  },
  {
    id: 'balanced',
    name: 'Équilibré',
    description: 'Un bon mélange d\'activités et de temps libre',
    icon: '🙂'
  },
  {
    id: 'intensive',
    name: 'Intensif',
    description: 'Maximum d\'activités et d\'expériences',
    icon: '🚀'
  }
];

const canProceed = computed(() => {
  return selectedAdventure.value !== '' && 
         selectedAmbiance.value !== '' && 
         selectedActivities.value.length > 0 && 
         selectedRhythm.value !== '';
});

const selectAdventure = (id) => {
  selectedAdventure.value = id;
};

const selectAmbiance = (id) => {
  selectedAmbiance.value = id;
};

const toggleActivity = (value) => {
  const index = selectedActivities.value.indexOf(value);
  if (index > -1) {
    selectedActivities.value.splice(index, 1);
  } else {
    selectedActivities.value.push(value);
  }
};

const selectRhythm = (id) => {
  selectedRhythm.value = id;
};

const previousStep = () => {
  router.push('/experience');
};

const nextStep = () => {
  if (canProceed.value) {
    // Sauvegarder les préférences
    const preferences = {
      adventure: selectedAdventure.value,
      ambiance: selectedAmbiance.value,
      activities: selectedActivities.value,
      rhythm: selectedRhythm.value
    };
    
    localStorage.setItem('tripPreferences', JSON.stringify(preferences));
    router.push('/create-trip');
  }
};
</script>

<style scoped>
.personalize-trip-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
}

.hero-section {
  padding: 120px 20px 60px;
  max-width: 1200px;
  margin: 0 auto;
}

.hero-content {
  text-align: center;
}

.hero-content h1 {
  font-size: 3.5rem;
  margin-bottom: 20px;
}

.hero-desc {
  font-size: 1.2rem;
  color: var(--miwa-text-muted);
  margin-bottom: 60px;
}

.adventure-selection,
.ambiance-selection,
.activities-selection,
.rhythm-selection {
  margin-bottom: 60px;
}

.adventure-selection h2,
.ambiance-selection h2,
.activities-selection h2,
.rhythm-selection h2 {
  font-size: 2rem;
  margin-bottom: 30px;
  color: var(--miwa-text-dark);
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
.rhythm-card {
  background: white;
  border-radius: 20px;
  padding: 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.adventure-card:hover,
.ambiance-card:hover,
.rhythm-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.adventure-card.selected,
.ambiance-card.selected,
.rhythm-card.selected {
  border-color: var(--miwa-rivera);
  background: linear-gradient(135deg, rgba(45, 156, 219, 0.05), rgba(16, 185, 129, 0.05));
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
}

.activity-card {
  background: white;
  border-radius: 15px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.activity-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

.activity-card.selected {
  border-color: var(--miwa-emerald);
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.05), rgba(45, 156, 219, 0.05));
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
  padding: 15px 30px;
  border-radius: 50px;
  border: 2px solid var(--miwa-text-muted);
  background: transparent;
  color: var(--miwa-text-muted);
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  border-color: var(--miwa-text-dark);
  color: var(--miwa-text-dark);
}

.btn-premium:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .hero-section {
    padding: 100px 20px 40px;
  }
  
  .hero-content h1 {
    font-size: 2.5rem;
  }
  
  .adventure-grid,
  .ambiance-grid,
  .rhythm-options {
    grid-template-columns: 1fr;
  }
  
  .activities-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .actions {
    flex-direction: column;
    align-items: center;
  }
  
  .btn-secondary,
  .btn-premium {
    width: 100%;
    max-width: 300px;
  }
}
</style>
