<template>
  <div class="personalize-trip">
    <!-- Background -->
    <div class="trip-background">
      <img src="../assets/backgroundImg.jpg" alt="Background" />
      <div class="background-overlay"></div>
    </div>

    <!-- Contenu au-dessus du fond -->
    <div class="trip-content">
      <div class="content-header">
        <h1>Personnalisez votre voyage</h1>
        <p>Dites-nous vos envies pour créer un itinéraire unique</p>
      </div>

      <div class="personalization-form">
        <!-- Étape 1: Type de voyage -->
        <div class="form-section">
          <h2>Quel type d'aventure vous inspire ?</h2>
          <div class="adventure-types">
            <div 
              v-for="type in adventureTypes" 
              :key="type.id"
              class="adventure-card"
              :class="{ selected: selectedAdventure === type.id }"
              @click="selectAdventure(type.id)"
            >
              <div class="adventure-icon">{{ type.icon }}</div>
              <h3>{{ type.title }}</h3>
              <p>{{ type.description }}</p>
            </div>
          </div>
        </div>

        <!-- Étape 2: Ambiance -->
        <div class="form-section">
          <h2>Quelle ambiance recherchez-vous ?</h2>
          <div class="ambiance-grid">
            <div 
              v-for="ambiance in ambiances" 
              :key="ambiance.id"
              class="ambiance-card"
              :class="{ selected: selectedAmbiance === ambiance.id }"
              @click="selectAmbiance(ambiance.id)"
            >
              <div class="ambiance-color" :style="{ backgroundColor: ambiance.color }"></div>
              <h4>{{ ambiance.name }}</h4>
              <p>{{ ambiance.description }}</p>
            </div>
          </div>
        </div>

        <!-- Étape 3: Activités préférées -->
        <div class="form-section">
          <h2>Quelles activités vous intéressent le plus ?</h2>
          <div class="activities-grid">
            <div 
              v-for="activity in activities" 
              :key="activity.id"
              class="activity-item"
              :class="{ selected: selectedActivities.includes(activity.id) }"
              @click="toggleActivity(activity.id)"
            >
              <div class="activity-icon">{{ activity.icon }}</div>
              <span>{{ activity.name }}</span>
            </div>
          </div>
        </div>

        <!-- Étape 4: Rythme de voyage -->
        <div class="form-section">
          <h2>Quel rythme de voyage préférez-vous ?</h2>
          <div class="rhythm-options">
            <div 
              v-for="rhythm in rhythms" 
              :key="rhythm.id"
              class="rhythm-card"
              :class="{ selected: selectedRhythm === rhythm.id }"
              @click="selectRhythm(rhythm.id)"
            >
              <div class="rhythm-icon">{{ rhythm.icon }}</div>
              <h4>{{ rhythm.name }}</h4>
              <p>{{ rhythm.description }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Actions -->
      <div class="form-actions">
        <button @click="previousStep" class="btn-secondary">
          <ArrowLeft :size="20" />
          Précédent
        </button>
        <button @click="nextStep" class="btn-premium" :disabled="!canProceed">
          Suivant
          <ArrowRight :size="20" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { ArrowLeft, ArrowRight } from 'lucide-vue-next';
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
  },
  {
    id: 'authentic',
    title: 'Immersion Authentique',
    description: 'Voyagez comme un local, vivez des expériences uniques',
    icon: '🗺️'
  }
];

const ambiances = [
  {
    id: 'luxury',
    name: 'Luxe & Confort',
    description: 'Hébergements haut de gamme et services premium',
    color: '#FFD700'
  },
  {
    id: 'authentic',
    name: 'Authentique',
    description: 'Expériences locales et immersion culturelle',
    color: '#8B4513'
  },
  {
    id: 'adventure',
    name: 'Aventureux',
    description: 'Sortir des sentiers battus et expériences fortes',
    color: '#FF6B35'
  },
  {
    id: 'peaceful',
    name: 'Calme & Serein',
    description: 'Détente et tranquillité absolue',
    color: '#4A90E2'
  }
];

const activities = [
  { id: 'culture', name: 'Visites culturelles', icon: '🏛️' },
  { id: 'nature', name: 'Randonnées', icon: '🥾' },
  { id: 'beach', name: 'Plages', icon: '🏖️' },
  { id: 'food', name: 'Gastronomie', icon: '🍽️' },
  { id: 'crafts', name: 'Artisanat', icon: '🎨' },
  { id: 'music', name: 'Musique & Danse', icon: '🎵' },
  { id: 'wellness', name: 'Bien-être', icon: '🧘' },
  { id: 'photography', name: 'Photographie', icon: '📸' }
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

const toggleActivity = (id) => {
  const index = selectedActivities.value.indexOf(id);
  if (index > -1) {
    selectedActivities.value.splice(index, 1);
  } else {
    selectedActivities.value.push(id);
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
    // Sauvegarder les préférences et continuer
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
.personalize-trip {
  min-height: 100vh;
  position: relative;
  overflow-x: hidden;
}

.trip-background {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: -1;
}

.trip-background img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.background-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.3);
}

.trip-content {
  position: relative;
  z-index: 1;
  min-height: 100vh;
  padding: 80px 20px 40px;
  display: flex;
  flex-direction: column;
}

.content-header {
  text-align: center;
  margin-bottom: 50px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.content-header h1 {
  font-size: 3rem;
  color: white;
  margin-bottom: 15px;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
  font-weight: 700;
}

.content-header p {
  font-size: 1.2rem;
  color: rgba(255, 255, 255, 0.9);
  margin: 0;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
}

.personalization-form {
  flex: 1;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}

.form-section {
  margin-bottom: 50px;
}

.form-section h2 {
  font-size: 2rem;
  color: white;
  margin-bottom: 30px;
  text-align: center;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
}

.adventure-types {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 25px;
}

.adventure-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  padding: 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.adventure-card:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: var(--miwa-turquoise);
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 179, 164, 0.3);
}

.adventure-card.selected {
  background: rgba(0, 179, 164, 0.2);
  border-color: var(--miwa-turquoise);
  border-width: 3px;
}

.adventure-icon {
  font-size: 3rem;
  margin-bottom: 20px;
}

.adventure-card h3 {
  color: white;
  margin: 0 0 15px 0;
  font-size: 1.3rem;
}

.adventure-card p {
  color: rgba(255, 255, 255, 0.8);
  margin: 0;
  line-height: 1.5;
}

.ambiance-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.ambiance-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.2);
  border-radius: 15px;
  padding: 25px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.ambiance-card:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: var(--miwa-turquoise);
  transform: translateY(-3px);
}

.ambiance-card.selected {
  background: rgba(255, 255, 255, 0.2);
  border-color: var(--miwa-turquoise);
  border-width: 3px;
}

.ambiance-color {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  margin: 0 auto 15px;
  border: 2px solid rgba(255, 255, 255, 0.3);
}

.ambiance-card h4 {
  color: white;
  margin: 0 0 10px 0;
  font-size: 1.1rem;
}

.ambiance-card p {
  color: rgba(255, 255, 255, 0.8);
  margin: 0;
  font-size: 0.9rem;
}

.activities-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 15px;
}

.activity-item {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.2);
  border-radius: 12px;
  padding: 20px 15px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 10px;
}

.activity-item:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: var(--miwa-turquoise);
  transform: translateY(-2px);
}

.activity-item.selected {
  background: rgba(0, 179, 164, 0.2);
  border-color: var(--miwa-turquoise);
  border-width: 2px;
}

.activity-icon {
  font-size: 1.5rem;
}

.activity-item span {
  color: white;
  font-weight: 500;
  font-size: 0.95rem;
}

.rhythm-options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.rhythm-card {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 2px solid rgba(255, 255, 255, 0.2);
  border-radius: 15px;
  padding: 25px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.rhythm-card:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: var(--miwa-turquoise);
  transform: translateY(-3px);
}

.rhythm-card.selected {
  background: rgba(0, 179, 164, 0.2);
  border-color: var(--miwa-turquoise);
  border-width: 3px;
}

.rhythm-icon {
  font-size: 2rem;
  margin-bottom: 15px;
}

.rhythm-card h4 {
  color: white;
  margin: 0 0 10px 0;
  font-size: 1.1rem;
}

.rhythm-card p {
  color: rgba(255, 255, 255, 0.8);
  margin: 0;
  font-size: 0.9rem;
}

.form-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 50px;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
  z-index: 10;
  position: relative;
}

.btn-secondary,
.btn-premium {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 30px;
  border-radius: 50px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  min-height: 50px;
  position: relative;
  z-index: 5;
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border: 2px solid var(--miwa-turquoise);
  color: var(--miwa-turquoise);
}

.btn-secondary:hover {
  background: var(--miwa-turquoise);
  color: white;
}

.btn-premium {
  background: var(--miwa-turquoise);
  border: none;
  color: white;
}

.btn-premium:hover:not(:disabled) {
  background: var(--miwa-turquoise-dark);
  transform: translateY(-2px);
  box-shadow: 0 5px 20px rgba(0, 179, 164, 0.4);
}

.btn-premium:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Responsive */
@media (max-width: 480px) {
  .trip-content {
    padding: 80px 10px 30px;
  }
  
  .content-header h1 {
    font-size: 2rem;
  }
  
  .content-header p {
    font-size: 0.9rem;
  }
  
  .form-section h2 {
    font-size: 1.4rem;
    margin-bottom: 20px;
  }
  
  .adventure-types {
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
  }
  
  .adventure-card {
    padding: 20px 15px;
  }
  
  .adventure-icon {
    font-size: 2rem;
    margin-bottom: 15px;
  }
  
  .adventure-card h3 {
    font-size: 1.1rem;
  }
  
  .ambiance-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
  
  .ambiance-card {
    padding: 20px 15px;
  }
  
  .ambiance-color {
    width: 30px;
    height: 30px;
    margin: 0 auto 10px;
  }
  
  .ambiance-card h4 {
    font-size: 1rem;
  }
  
  .activities-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
  }
  
  .activity-item {
    padding: 15px 10px;
    flex-direction: column;
    gap: 8px;
  }
  
  .activity-icon {
    font-size: 1.2rem;
  }
  
  .rhythm-options {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
  
  .rhythm-card {
    padding: 20px 15px;
  }
  
  .rhythm-icon {
    font-size: 1.5rem;
    margin-bottom: 10px;
  }
  
  .rhythm-card h4 {
    font-size: 1rem;
  }
  
  .form-actions {
    flex-direction: column;
    gap: 15px;
    max-width: 250px;
  }
}
</style>
