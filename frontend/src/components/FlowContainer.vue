<template>
  <div class="flow-container glass-premium">
    <div class="flow-header">
      <p class="pre-title">Création sur mesure</p>
      <h1>Personnalisez votre voyage</h1>
      <p class="subtitle">Dites-nous vos envies pour construire un itinéraire unique</p>
    </div>

    <!-- Timeline indicator -->
    <div class="timeline-wrapper">
      <div class="timeline">
        <div class="timeline-track"></div>
        <div class="timeline-progress" :style="{ width: ((currentStep) / 7) * 100 + '%' }"></div>
        
        <div 
          v-for="i in 8" 
          :key="i"
          class="timeline-dot"
          :class="{ active: currentStep >= i - 1 }"
          :style="{ left: ((i - 1) / 7) * 100 + '%' }"
        >
          <div class="dot-inner"></div>
        </div>
      </div>
    </div>

    <div class="flow-content-wrapper">
      <transition name="slide-up" mode="out-in">
        
        <!-- Étape 1: Voyageurs -->
        <div v-if="currentStep === 0" class="step-section" key="step0">
          <div class="step-meta">Étape 1 sur 8</div>
          <h2>Avec qui partez-vous ?</h2>
          <div class="cards-grid experience-options">
            <div 
              v-for="type in experienceTypes" 
              :key="type.value"
              class="option-card experience-card"
              :class="{ selected: selectedExperience === type.value }"
              @click="selectExperience(type.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="experience-icon">{{ type.icon }}</div>
                <div class="experience-label">{{ type.label }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 2: Durée -->
        <div v-else-if="currentStep === 1" class="step-section" key="step1">
          <div class="step-meta">Étape 2 sur 8</div>
          <h2>Combien de temps souhaitez-vous partir ?</h2>
          <div class="cards-grid duration-options">
            <div 
              v-for="duration in durations" 
              :key="duration.value"
              class="option-card duration-card"
              :class="{ selected: selectedDuration === duration.value }"
              @click="selectDuration(duration.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="duration-value">{{ duration.value }}<small>j</small></div>
                <div class="duration-label">{{ duration.label }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 3: Budget -->
        <div v-else-if="currentStep === 2" class="step-section" key="step2">
          <div class="step-meta">Étape 3 sur 8</div>
          <h2>Quel est votre budget total estimé ?</h2>
          <div class="cards-grid budget-options">
            <div 
              v-for="budget in budgets" 
              :key="budget.value"
              class="option-card budget-card"
              :class="{ selected: selectedBudget === budget.value }"
              @click="selectBudget(budget.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="budget-amount">{{ budget.amount }}€</div>
                <div class="budget-label">{{ budget.label }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 4: Rythme (Intensité) -->
        <div v-else-if="currentStep === 3" class="step-section" key="step3">
          <div class="step-meta">Étape 4 sur 8</div>
          <h2>Quel rythme de visite préférez-vous ?</h2>
          <div class="cards-grid rhythm-options">
            <div 
              v-for="rhythm in rhythms" 
              :key="rhythm.value"
              class="option-card experience-card"
              :class="{ selected: selectedRhythm === rhythm.value }"
              @click="selectRhythm(rhythm.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="experience-icon">{{ rhythm.icon }}</div>
                <div class="experience-label">{{ rhythm.label }}</div>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Étape 5: Style / Hébergement -->
        <div v-else-if="currentStep === 4" class="step-section" key="step4">
          <div class="step-meta">Étape 5 sur 8</div>
          <h2>Votre style d'hébergement ?</h2>
          <div class="cards-grid style-options">
            <div 
              v-for="style in styles" 
              :key="style.value"
              class="option-card experience-card"
              :class="{ selected: selectedStyle === style.value }"
              @click="selectStyle(style.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="experience-icon">{{ style.icon }}</div>
                <div class="experience-label">{{ style.label }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 6: Type de séjour (Fixe ou Itinérant) -->
        <div v-else-if="currentStep === 5" class="step-section" key="step5">
          <div class="step-meta">Étape 6 sur 8</div>
          <h2>Comment concevez-vous votre séjour ?</h2>
          <div class="cards-grid transport-options">
            <div 
              v-for="mob in mobilities" 
              :key="mob.value"
              class="option-card experience-card"
              :class="{ selected: selectedMobility === mob.value }"
              @click="selectMobility(mob.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="experience-icon">{{ mob.icon }}</div>
                <div class="experience-label" style="font-size: 1.1rem; margin-bottom: 5px;">{{ mob.label }}</div>
                <div style="font-size: 0.8rem; opacity: 0.8;">{{ mob.desc }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 7: Transport -->
        <div v-else-if="currentStep === 6" class="step-section" key="step6">
          <div class="step-meta">Étape 7 sur 8</div>
          <h2>Comment souhaitez-vous vous déplacer ?</h2>
          <div class="cards-grid transport-options">
            <div 
              v-for="transport in transports" 
              :key="transport.value"
              class="option-card experience-card"
              :class="{ selected: selectedTransport === transport.value }"
              @click="selectTransport(transport.value)"
            >
              <div class="card-glow"></div>
              <div class="card-content">
                <div class="experience-icon">{{ transport.icon }}</div>
                <div class="experience-label" style="font-size: 1.1rem; margin-bottom: 5px;">{{ transport.label }}</div>
                <div style="font-size: 0.8rem; opacity: 0.8;">{{ transport.desc }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Étape 8: Activités -->
        <div v-else-if="currentStep === 7" class="step-section" key="step7">
          <div class="step-meta text-emerald-400">Étape 8 sur 8</div>
          <h2>Quelles activités et lieux vous font vibrer ?</h2>
          <p class="step-hint">Sélectionnez plusieurs envies pour un itinéraire personnalisé</p>
          
          <div class="activities-grid-container">
            <div class="cards-grid activities-grid">
              <div 
                v-for="act in activities" 
                :key="act.value"
                class="option-card activity-item"
                :class="{ selected: selectedActivities.includes(act.value) }"
                @click="toggleActivity(act.value)"
              >
                <div class="card-glow"></div>
                
                <div class="activity-visual">
                  <div class="icon-wrapper">
                    <span class="activity-icon-emoji">{{ act.icon }}</span>
                  </div>
                </div>
                
                <div class="activity-info">
                  <span class="activity-label">{{ act.label }}</span>
                </div>
    
              </div>
            </div>
          </div>
        </div>

      </transition>
    </div>

    <!-- Actions -->
    <div class="flow-actions">
      <button 
        @click="previousStep" 
        class="btn-back" 
        :class="{ hidden: currentStep === 0 }"
      >
        <span class="icon">←</span> <span class="text">Retour</span>
      </button>

      <button 
        v-if="currentStep === 7"
        @click="completeFlow" 
        class="btn-magic" 
        :disabled="!canProceedToNext"
      >
        <span class="magic-text">✨ Générer l'itinéraire</span>
        <div class="magic-shimmer"></div>
      </button>
      
      <div v-else class="action-spacer text-muted">
        Choisissez une option pour continuer
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue';

const emit = defineEmits(['flow-complete', 'progress-update']);

const currentStep = ref(0);

// Auto scroll to top on step change
watch(currentStep, () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});
const selectedExperience = ref('');
const selectedDuration = ref('');
const selectedBudget = ref('');
const selectedRhythm = ref('');
const selectedStyle = ref('');
const selectedMobility = ref('');
const selectedTransport = ref('');
const selectedActivities = ref([]);

const experienceTypes = [
  { value: 'solo', icon: '🧍', label: 'Solo trip' },
  { value: 'couple', icon: '💑', label: 'En couple' },
  { value: 'family', icon: '👨‍👩‍👧‍👦', label: 'En famille' },
  { value: 'friends', icon: '🍻', label: 'Entre amis' }
];

const durations = [
  { value: 3, label: 'Un week-end' },
  { value: 5, label: 'Court séjour' },
  { value: 7, label: 'Une belle semaine' },
  { value: 14, label: 'Longue exploration' }
];

const budgets = [
  { value: 'economy', amount: '800', label: 'Économique' },
  { value: 'comfort', amount: '1500', label: 'Confort' },
  { value: 'premium', amount: '3000', label: 'Premium' },
  { value: 'luxury', amount: '5000', label: 'Luxe absolu' }
];

const rhythms = [
  { value: 'calm', icon: '😌', label: 'Détendu (1-2/jour)' },
  { value: 'balanced', icon: '🙂', label: 'Équilibré (3/jour)' },
  { value: 'high', icon: '🚀', label: 'Intensif (4+/jour)' }
];

const styles = [
  { value: 'standard', icon: '🛌', label: 'Standard / Local' },
  { value: 'comfort', icon: '🏨', label: 'Hôtel 3-4★' },
  { value: 'premium', icon: '💎', label: 'Luxe / Resorts 5★' },
  { value: 'domicile', icon: '🏠', label: 'Mon Domicile' }
];

const mobilities = [
  { value: 'fixed', icon: '🚩', label: 'Point Fixe', desc: 'Je reste dans le même hôtel tout le séjour.' },
  { value: 'nomadic', icon: '🗺️', label: 'Aventure Itinérante', desc: 'Je change d\'hôtel selon les zones visitées.' }
];

const transports = [
  { value: 'miwa', icon: '🛡️', label: 'Transport Sécurisé MiWa', desc: 'Confort, Yango ou Gozem inclus.' },
  { value: 'private', icon: '🚕', label: 'Voiture privée / Taxi', desc: 'Je gère moi-même mon transport.' }
];

const activities = [
  { value: 'culture', icon: '🏛️', label: 'Histoire & Culture' },
  { value: 'beach', icon: '🏖️', label: 'Plage & Océan' },
  { value: 'adventure', icon: '🏔️', label: 'Aventure & Nature' },
  { value: 'food', icon: '🍲', label: 'Restaurants & Saveurs' },
  { value: 'bar', icon: '🍹', label: 'Bars & Lounges' },
  { value: 'nightlife', icon: '🪩', label: 'Boîtes de nuit' },
  { value: 'luxury', icon: '💎', label: 'Lieux VIP & Hôtels' },
  { value: 'relax', icon: '😌', label: 'Détente & Spa' },
  { value: 'crafts', icon: '🏺', label: 'Artisanat & Marchés' },
  { value: 'music', icon: '🥁', label: 'Musique & Danse' },
  { value: 'photography', icon: '📸', label: 'Photographie' },
  { value: 'religion', icon: '🕌', label: 'Religion & Vaudou' }
];

const canProceedToNext = computed(() => {
  if (currentStep.value === 0) return selectedExperience.value !== '';
  if (currentStep.value === 1) return selectedDuration.value !== '';
  if (currentStep.value === 2) return selectedBudget.value !== '';
  if (currentStep.value === 3) return selectedRhythm.value !== '';
  if (currentStep.value === 4) return selectedStyle.value !== '';
  if (currentStep.value === 5) return selectedMobility.value !== '';
  if (currentStep.value === 6) return selectedTransport.value !== '';
  if (currentStep.value === 7) return selectedActivities.value.length > 0;
  return false;
});

const selectExperience = (type) => {
  if (selectedExperience.value === type) return;
  selectedExperience.value = type;
  autoProceed();
};

const selectDuration = (duration) => {
  if (selectedDuration.value === duration) return;
  selectedDuration.value = duration;
  autoProceed();
};

const selectBudget = (budget) => {
  if (selectedBudget.value === budget) return;
  selectedBudget.value = budget;
  autoProceed();
};

const selectRhythm = (rhythm) => {
  if (selectedRhythm.value === rhythm) return;
  selectedRhythm.value = rhythm;
  autoProceed();
};

const selectStyle = (style) => {
  if (selectedStyle.value === style) return;
  selectedStyle.value = style;
  autoProceed();
};

const selectMobility = (mobility) => {
  if (selectedMobility.value === mobility) return;
  selectedMobility.value = mobility;
  autoProceed();
};

const selectTransport = (transport) => {
  if (selectedTransport.value === transport) return;
  selectedTransport.value = transport;
  autoProceed();
};

const toggleActivity = (activity) => {
  const index = selectedActivities.value.indexOf(activity);
  if (index > -1) {
    selectedActivities.value.splice(index, 1);
  } else {
    selectedActivities.value.push(activity);
  }
};

const autoProceed = () => {
  setTimeout(() => {
    if (currentStep.value < 7) {
      currentStep.value++;
      emit('progress-update', (currentStep.value / 7) * 100);
    }
  }, 450);
};

const previousStep = () => {
  if (currentStep.value > 0) {
    currentStep.value--;
    emit('progress-update', (currentStep.value / 7) * 100);
  }
};

const completeFlow = () => {
  const flowData = {
    profil: selectedExperience.value,
    duree: selectedDuration.value,
    budget: selectedBudget.value,
    rhythm: selectedRhythm.value,
    style: selectedStyle.value,
    mobility: selectedMobility.value,
    transport: selectedTransport.value,
    activites: selectedActivities.value
  };
  emit('flow-complete', flowData);
};
</script>

<style scoped>
.glass-premium {
  background: rgba(26, 26, 26, 0.45);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 32px;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255,255,255,0.05) inset;
}

.flow-container {
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 50px;
  color: white;
  position: relative;
  overflow: hidden;
}

/* Header */
.flow-header {
  text-align: center;
  margin-bottom: 40px;
}
.pre-title {
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--miwa-rivera);
  font-weight: 700;
  margin-bottom: 12px;
}
.flow-header h1 {
  font-size: clamp(2rem, 5vw, 3.2rem);
  font-weight: 800;
  margin-bottom: 15px;
  letter-spacing: -0.02em;
}
.subtitle {
  font-size: 1.15rem;
  color: var(--miwa-text-rivera);
}

/* Timeline */
.timeline-wrapper {
  padding: 20px 40px 50px;
}
.timeline {
  position: relative;
  height: 4px;
  width: 100%;
}
.timeline-track {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 4px;
}
.timeline-progress {
  position: absolute;
  top: 0; left: 0; bottom: 0;
  background: var(--miwa-emerald);
  border-radius: 4px;
  transition: width 0.6s cubic-bezier(0.2, 0.8, 0.2, 1);
  box-shadow: 0 0 10px var(--miwa-emerald);
}
.timeline-dot {
  position: absolute;
  top: 50%;
  transform: translate(-50%, -50%);
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: rgba(26,26,26,0.8);
  border: 3px solid rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.4s ease;
  z-index: 2;
}
.timeline-dot.active {
  border-color: var(--miwa-emerald);
  background: var(--miwa-emerald);
  box-shadow: 0 0 15px rgba(16, 185, 129, 0.5);
}
.dot-inner {
  width: 8px;
  height: 8px;
  background: transparent;
  border-radius: 50%;
  transition: background 0.4s;
}
.timeline-dot.active .dot-inner {
  background: white;
}

/* Contenu des étapes */
.flow-content-wrapper {
  min-height: 420px;
  position: relative;
}
.step-section {
  width: 100%;
}
.step-meta {
  text-align: center;
  font-size: 0.85rem;
  color: rgba(255,255,255,0.5);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 8px;
  color: var(--miwa-text-rivera);
}
.step-section h2 {
  text-align: center;
  font-size: 1.8rem;
  font-weight: 700;
  margin-bottom: 35px;
}
.step-hint {
  text-align: center;
  font-size: 0.9rem;
  color: var(--miwa-text-rivera);
  opacity: 0.8;
  margin-top: -20px;
  margin-bottom: 30px;
}

/* Grille des cartes */
.cards-grid {
  display: grid;
  gap: 20px;
}
.budget-options, .duration-options, .experience-options,
.rhythm-options, .style-options, .transport-options {
  grid-template-columns: repeat(2, 1fr); /* Toujours 2 colonnes */
}
.rhythm-options {
  grid-template-columns: repeat(2, 1fr);
}

.rhythm-options .experience-card:last-child {
  grid-column: span 2;
}

.activities-grid {
  grid-template-columns: repeat(4, 1fr);
}

/* Styles des cartes interactives */
.option-card {
  position: relative;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 30px 20px;
  text-align: center;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  overflow: hidden;
}
.card-content {
  position: relative;
  z-index: 2;
}
.card-glow {
  position: absolute;
  inset: 0;
  background: radial-gradient(circle at center, rgba(16, 185, 129, 0.4) 0%, transparent 70%);
  opacity: 0;
  transition: opacity 0.4s ease;
  z-index: 1;
}

.option-card:hover {
  transform: translateY(-5px) scale(1.02);
  border-color: rgba(255, 255, 255, 0.3);
  background: rgba(255, 255, 255, 0.08);
}
.option-card:hover .card-glow {
  opacity: 0.5;
}

.option-card.selected {
  border-color: var(--miwa-emerald);
  background: rgba(16, 185, 129, 0.15);
  transform: translateY(-5px) scale(1.04);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3), 0 0 20px rgba(16, 185, 129, 0.2) inset;
}
.option-card.selected .card-glow {
  opacity: 1;
}

/* Contenus des cartes */
.budget-amount, .duration-value {
  font-size: 2.2rem;
  font-weight: 800;
  font-family: 'Outfit', sans-serif;
  margin-bottom: 8px;
  background: linear-gradient(180deg, #FFFFFF 0%, #E2E8F0 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
}
.duration-value small {
  font-size: 1.2rem;
  font-weight: 600;
}
.budget-label, .duration-label, .experience-label, .activity-name {
  font-size: 1.05rem;
  color: rgba(255,255,255,0.85);
  font-weight: 600;
}
.experience-icon {
  font-size: 3.5rem;
  margin-bottom: 12px;
  display: inline-block;
  transition: transform 0.3s;
}
.experience-card:hover .experience-icon {
  transform: scale(1.15) rotate(5deg);
}

/* Grille Activités Spéciale */
.activities-grid-container {
  max-width: 100%;
}
.activities-grid {
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 15px;
}

.activity-item {
  padding: 24px 15px;
  min-height: 150px;
  background: rgba(255, 255, 255, 0.04);
  backdrop-filter: blur(8px);
  position: relative;
  display: flex;
  flex-direction: column;
  border-radius: 20px;
  transition: all 0.35s var(--ease-premium);
}

.activity-visual {
  margin-bottom: 12px;
  display: flex;
  justify-content: center;
}

.icon-wrapper {
  width: 58px;
  height: 58px;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.2rem;
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.activity-label {
  font-size: 0.9rem;
  font-weight: 700;
  color: rgba(255,255,255,0.9);
  display: block;
}

.selection-indicator {
  position: absolute;
  top: 10px;
  right: 10px;
  z-index: 5;
}

.check-box {
  background: var(--miwa-emerald);
  color: white;
  width: 22px;
  height: 22px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 10px rgba(16, 185, 129, 0.4);
}

/* Selected state improvements */
.activity-item.selected {
  background: rgba(16, 185, 129, 0.12);
  border-color: var(--miwa-emerald);
}
.activity-item.selected .icon-wrapper {
  background: var(--miwa-emerald);
  color: white;
  transform: scale(1.1);
}

@keyframes popIn {
  0% { transform: scale(0.5); opacity: 0; }
  100% { transform: scale(1); opacity: 1; }
}

:root {
  --ease-premium: cubic-bezier(0.2, 0.8, 0.2, 1);
}

/* Actions footer */
.flow-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 40px;
  min-height: 60px;
  padding-top: 20px;
  border-top: 1px solid rgba(255,255,255,0.1);
}

.btn-back {
  background: transparent;
  border: none;
  color: rgba(255,255,255,0.6);
  font-size: 1.05rem;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 15px;
  border-radius: 50px;
  transition: all 0.3s;
}
.btn-back:hover {
  color: white;
  background: rgba(255,255,255,0.1);
}
.btn-back.hidden {
  opacity: 0;
  pointer-events: none;
}

.text-muted {
  color: rgba(255,255,255,0.5);
  font-size: 0.95rem;
  font-style: italic;
}

.btn-magic {
  position: relative;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  border: none;
  padding: 18px 40px;
  border-radius: 50px;
  color: white;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  overflow: hidden;
  box-shadow: 0 10px 25px rgba(45, 156, 219, 0.35);
  transition: all 0.3s ease;
}
.btn-magic:hover:not(:disabled) {
  transform: translateY(-3px);
  box-shadow: 0 15px 35px rgba(45, 156, 219, 0.5);
}
.btn-magic:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  background: rgba(255,255,255,0.1);
  box-shadow: none;
}
.magic-text { position: relative; z-index: 2; }
.magic-shimmer {
  position: absolute;
  top: 0; left: -100%;
  width: 50%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
  transform: skewX(-20deg);
  animation: shimmer 2.5s infinite;
  z-index: 1;
}
@keyframes shimmer {
  0% { left: -100%; }
  100% { left: 200%; }
}

/* Animations de changement d'étape */
.slide-up-enter-active,
.slide-up-leave-active {
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}
.slide-up-enter-from {
  opacity: 0;
  transform: translateY(30px) scale(0.98);
}
.slide-up-leave-to {
  opacity: 0;
  transform: translateY(-30px) scale(0.98);
}

/* Responsive */
@media (max-width: 768px) {
  .flow-container {
    padding: 40px 25px;
    border-radius: 20px;
  }
  .flow-header h1 { font-size: 2rem; }
  /* Garder les mêmes colonnes que sur PC - PAS DE CHANGEMENT */
  .activities-grid {
    grid-template-columns: repeat(3, 1fr);
  }
  .timeline-wrapper { padding: 10px 10px 30px; }
  .flow-actions { flex-direction: column; gap: 20px; }
  
  .option-card {
    padding: 18px 12px;
  }
}

@media (max-width: 480px) {
  .activities-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
  .activity-item {
    padding: 16px 10px;
    min-height: 120px;
  }
  .icon-wrapper {
    width: 48px;
    height: 48px;
    font-size: 1.8rem;
  }
  .activity-label {
    font-size: 0.8rem;
  }
  .budget-amount, .duration-value {
    font-size: 1.6rem;
  }
  .btn-magic { 
    width: 100%; 
    padding: 15px 25px;
    font-size: 1rem;
  }
}

</style>
