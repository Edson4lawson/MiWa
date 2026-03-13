<template>
  <div class="create-trip-page">
    <!-- Header -->
    <section class="header-section" data-aos="fade-down">
      <div class="header-content">
        <h1 class="text-gradient">Créer votre voyage</h1>
        <p>Raffinez les détails de votre expérience personnalisée</p>
      </div>
    </section>

    <!-- Trip Details -->
    <section class="trip-details">
      <div class="details-container">
        <!-- Budget Details -->
        <div class="budget-section glass" data-aos="fade-right" data-aos-delay="100">
          <h2>Budget détaillé</h2>
          <div class="budget-breakdown">
            <div class="budget-item">
              <label>Hébergement</label>
              <input type="range" v-model="budgetBreakdown.accommodation" min="0" max="100" />
              <span>{{ budgetBreakdown.accommodation }}%</span>
            </div>
            <div class="budget-item">
              <label>Activités</label>
              <input type="range" v-model="budgetBreakdown.activities" min="0" max="100" />
              <span>{{ budgetBreakdown.activities }}%</span>
            </div>
            <div class="budget-item">
              <label>Transport</label>
              <input type="range" v-model="budgetBreakdown.transport" min="0" max="100" />
              <span>{{ budgetBreakdown.transport }}%</span>
            </div>
            <div class="budget-item">
              <label>Restauration</label>
              <input type="range" v-model="budgetBreakdown.food" min="0" max="100" />
              <span>{{ budgetBreakdown.food }}%</span>
            </div>
          </div>
        </div>

        <!-- Accommodation Preferences -->
        <div class="accommodation-section glass" data-aos="fade-left" data-aos-delay="200">
          <h2>Préférences d'hébergement</h2>
          <div class="accommodation-options">
            <div 
              v-for="option in accommodationOptions" 
              :key="option.id"
              class="accommodation-card"
              :class="{ selected: selectedAccommodation === option.id }"
              @click="selectAccommodation(option.id)"
            >
              <div class="accommodation-icon">{{ option.icon }}</div>
              <h3>{{ option.name }}</h3>
              <p>{{ option.description }}</p>
              <div class="accommodation-price">{{ option.priceRange }}</div>
            </div>
          </div>
        </div>

        <!-- Transport Preferences -->
        <div class="transport-section glass" data-aos="fade-right" data-aos-delay="300">
          <h2>Options de transport</h2>
          <div class="transport-options">
            <div 
              v-for="option in transportOptions" 
              :key="option.id"
              class="transport-card"
              :class="{ selected: selectedTransport === option.id }"
              @click="selectTransport(option.id)"
            >
              <div class="transport-icon">{{ option.icon }}</div>
              <h3>{{ option.name }}</h3>
              <p>{{ option.description }}</p>
              <div class="transport-price">{{ option.price }}</div>
            </div>
          </div>
        </div>

        <!-- Special Requests -->
        <div class="special-section glass" data-aos="fade-up" data-aos-delay="400">
          <h2>Demandes spéciales</h2>
          <div class="special-options">
            <div 
              v-for="request in specialRequests" 
              :key="request.id"
              class="special-card"
              :class="{ selected: selectedSpecials.includes(request.id) }"
              @click="toggleSpecial(request.id)"
            >
              <div class="special-icon">{{ request.icon }}</div>
              <h3>{{ request.name }}</h3>
              <p>{{ request.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Actions -->
    <section class="actions-section" data-aos="fade-up" data-aos-delay="500">
      <div class="actions-container">
        <button @click="previousStep" class="btn-secondary">Précédent</button>
        <button @click="generateTrip" class="btn-premium">Générer mon voyage</button>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();

const budgetBreakdown = ref({
  accommodation: 40,
  activities: 30,
  transport: 15,
  food: 15
});

const selectedAccommodation = ref('');
const selectedTransport = ref('');
const selectedSpecials = ref([]);

const accommodationOptions = [
  {
    id: 'luxury',
    name: 'Hôtel 5★',
    description: 'Établissements de luxe avec services premium',
    icon: '🏨',
    priceRange: '150-300€/nuit'
  },
  {
    id: 'boutique',
    name: 'Boutique Hotel',
    description: 'Hôtels charmants et authentiques',
    icon: '🏪',
    priceRange: '80-150€/nuit'
  },
  {
    id: 'eco',
    name: 'Éco-lodge',
    description: 'Hébergements écologiques et nature',
    icon: '🌿',
    priceRange: '40-80€/nuit'
  },
  {
    id: 'villa',
    name: 'Villa Privée',
    description: 'Locations exclusives avec espace privatif',
    icon: '🏡',
    priceRange: '200-500€/nuit'
  }
];

const transportOptions = [
  {
    id: 'chauffeur',
    name: 'Chauffeur Privé',
    description: 'Voiture avec chauffeur dédié',
    icon: '🚗',
    price: '80€/jour'
  },
  {
    id: 'rental',
    name: 'Location Voiture',
    description: 'Voiture de location autonome',
    icon: '🔑',
    price: '40€/jour'
  },
  {
    id: 'public',
    name: 'Transport Public',
    description: 'Bus et taxis locaux',
    icon: '🚌',
    price: '10€/jour'
  },
  {
    id: 'mixed',
    name: 'Mixte',
    description: 'Combinaison de plusieurs options',
    icon: '🔄',
    price: 'Variable'
  }
];

const specialRequests = [
  {
    id: 'guide',
    name: 'Guide Privé',
    description: 'Guide francophone dédié',
    icon: '👤'
  },
  {
    id: 'photographer',
    name: 'Photographe',
    description: 'Séance photo professionnelle',
    icon: '📸'
  },
  {
    id: 'cooking',
    name: 'Cours de Cuisine',
    description: 'Atelier culinaire béninois',
    icon: '🍳'
  },
  {
    id: 'wellness',
    name: 'Bien-être',
    description: 'Massage et soins spa',
    icon: '💆'
  },
  {
    id: 'adventure',
    name: 'Sport Extrême',
    description: 'Activités sportives intenses',
    icon: '🏃'
  },
  {
    id: 'cultural',
    name: 'Immersion Culturelle',
    description: 'Expériences avec les locaux',
    icon: '🎭'
  }
];

const selectAccommodation = (id) => {
  selectedAccommodation.value = id;
};

const selectTransport = (id) => {
  selectedTransport.value = id;
};

const toggleSpecial = (id) => {
  const index = selectedSpecials.value.indexOf(id);
  if (index > -1) {
    selectedSpecials.value.splice(index, 1);
  } else {
    selectedSpecials.value.push(id);
  }
};

const previousStep = () => {
  // Option 1: Retour vers PersonalizeTrip (logique actuelle)
  router.push('/personalize-trip');
  
  // Option 2: Retour direct vers Experience (plus rapide)
  // router.push('/experience');
  
  // Option 3: Retour vers FlowContainer (recommencer les questions)
  // router.push('/experience');
};

const generateTrip = () => {
  // Combiner toutes les préférences
  const tripData = {
    ...JSON.parse(localStorage.getItem('tripPreferences') || '{}'),
    budgetBreakdown: budgetBreakdown.value,
    accommodation: selectedAccommodation.value,
    transport: selectedTransport.value,
    specialRequests: selectedSpecials.value
  };
  
  // Sauvegarder et rediriger vers la génération
  localStorage.setItem('tripData', JSON.stringify(tripData));
  router.push('/experience');
};

onMounted(() => {
  // Initialiser AOS pour les animations
  AOS.init({
    duration: 1000,
    once: false,
    offset: 100
  });
  
  // Charger les préférences sauvegardées
  const saved = localStorage.getItem('tripPreferences');
  if (saved) {
    const preferences = JSON.parse(saved);
    // Utiliser les préférences si disponibles
  }
});
</script>

<style scoped>
.create-trip-page {
  min-height: 100vh;
  background-image: url('../assets/backgroundImg.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  position: relative;
}

/* Overlay retiré pour meilleure visibilité du background */

.create-trip-page > * {
  position: relative;
  z-index: 2;
}

.header-section {
  padding: 120px 20px 60px;
  text-align: center;
}

.header-content h1 {
  font-size: 3.5rem;
  margin-bottom: 20px;
  color: white;
}

.header-content p {
  font-size: 1.2rem;
  color: rgba(255, 255, 255, 0.9);
}

.trip-details {
  padding: 0 20px 60px;
}

.details-container {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 30px;
}

.budget-section,
.accommodation-section,
.transport-section,
.special-section {
  padding: 30px;
}

.budget-section h2,
.accommodation-section h2,
.transport-section h2,
.special-section h2 {
  font-size: 1.5rem;
  margin-bottom: 20px;
  color: white;
}

.budget-breakdown {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.budget-item {
  display: flex;
  align-items: center;
  gap: 15px;
}

.budget-item label {
  min-width: 120px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.9);
}

.budget-item input[type="range"] {
  flex: 1;
  height: 6px;
  border-radius: 3px;
  background: rgba(255, 255, 255, 0.3);
  outline: none;
  transition: all 0.3s ease;
}

.budget-item input[type="range"]:hover {
  background: rgba(255, 255, 255, 0.4);
}

.budget-item input[type="range"]::-webkit-slider-thumb {
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.budget-item input[type="range"]::-webkit-slider-thumb:hover {
  transform: scale(1.2);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.budget-item span {
  min-width: 40px;
  text-align: right;
  font-weight: 700;
  color: #10b981;
}

.accommodation-options,
.transport-options,
.special-options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 15px;
}

.accommodation-card,
.transport-card,
.special-card {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 15px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  border: 2px solid transparent;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
  color: white;
  position: relative;
  overflow: hidden;
}

.accommodation-card::before,
.transport-card::before,
.special-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
  transition: left 0.5s ease;
}

.accommodation-card:hover::before,
.transport-card:hover::before,
.special-card:hover::before {
  left: 100%;
}

.accommodation-card:hover,
.transport-card:hover,
.special-card:hover {
  transform: translateY(-5px) scale(1.02);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.3);
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.3);
}

.accommodation-card.selected,
.transport-card.selected,
.special-card.selected {
  border-color: white;
  background: rgba(255, 255, 255, 0.2);
}

.accommodation-icon,
.transport-icon,
.special-icon {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.accommodation-price,
.transport-price {
  font-weight: 700;
  color: #10b981;
  margin-top: 10px;
}

.actions-section {
  padding: 0 20px 60px;
}

.actions-container {
  max-width: 600px;
  margin: 0 auto;
  display: flex;
  gap: 20px;
  justify-content: center;
}

.btn-secondary {
  padding: 15px 30px;
  border-radius: 50px;
  border: 2px solid rgba(255, 255, 255, 0.5);
  background: transparent;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.btn-secondary::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 50%;
  transform: translate(-50%, -50%);
  transition: width 0.6s ease, height 0.6s ease;
}

.btn-secondary:hover::before {
  width: 300px;
  height: 300px;
}

.btn-secondary:hover {
  border-color: white;
  background: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
}

.btn-premium {
  padding: 15px 30px;
  border-radius: 50px;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.btn-premium::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  transition: left 0.5s ease;
}

.btn-premium:hover::before {
  left: 100%;
}

.btn-premium:hover {
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 12px 25px rgba(45, 156, 219, 0.3);
}

@media (max-width: 768px) {
  .header-section {
    padding: 100px 20px 40px;
  }
  
  .header-content h1 {
    font-size: 2.5rem;
  }
  
  .header-content p {
    font-size: 1rem;
  }
  
  .details-container {
    grid-template-columns: 1fr;
    gap: 20px;
    padding: 0 15px;
  }
  
  .budget-section,
  .accommodation-section,
  .transport-section,
  .special-section {
    padding: 20px;
  }
  
  .budget-section h2,
  .accommodation-section h2,
  .transport-section h2,
  .special-section h2 {
    font-size: 1.2rem;
  }
  
  .budget-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .budget-item label {
    min-width: auto;
    font-size: 0.9rem;
  }
  
  .budget-item input[type="range"] {
    width: 100%;
    height: 8px;
  }
  
  .budget-item span {
    align-self: flex-end;
    font-weight: 700;
    color: #10b981;
    font-size: 0.9rem;
  }
  
  .accommodation-options,
  .transport-options,
  .special-options {
    grid-template-columns: 1fr;
    gap: 12px;
  }
  
  .accommodation-card,
  .transport-card,
  .special-card {
    padding: 15px;
    min-height: 100px;
  }
  
  .accommodation-icon,
  .transport-icon,
  .special-icon {
    font-size: 2rem;
    margin-bottom: 8px;
  }
  
  .accommodation-card h3,
  .transport-card h3,
  .special-card h3 {
    font-size: 1rem;
    margin-bottom: 5px;
  }
  
  .accommodation-price,
  .transport-price {
    font-size: 0.85rem;
    margin-top: 8px;
  }
  
  .actions-container {
    flex-direction: column;
    align-items: center;
    gap: 15px;
    padding: 20px 15px;
  }
  
  .btn-secondary,
  .btn-premium {
    width: 100%;
    max-width: 300px;
    padding: 18px 30px;
    font-size: 1rem;
  }
  
  .trip-details {
    padding: 0 0 40px;
  }
}

@media (max-width: 480px) {
  .header-content h1 {
    font-size: 2rem;
  }
  
  .budget-section,
  .accommodation-section,
  .transport-section,
  .special-section {
    padding: 15px;
  }
  
  .accommodation-card,
  .transport-card,
  .special-card {
    padding: 12px;
    min-height: 90px;
  }
  
  .accommodation-icon,
  .transport-icon,
  .special-icon {
    font-size: 1.8rem;
  }
  
  .budget-item input[type="range"] {
    height: 6px;
  }
}
</style>
