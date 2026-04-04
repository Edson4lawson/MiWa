<template>
  <div class="experience-page">
    <!-- Phase 1: Flow de questions -->
    <section v-if="currentPhase === 'flow'" class="flow-section">
      <div class="flow-container" data-aos="fade-up">
        <FlowContainer 
          @flow-complete="handleFlowComplete"
          @progress-update="updateProgress"
        />
      </div>
    </section>

    <!-- Phase 1.5: Authentification Obligatoire -->
    <section v-if="currentPhase === 'auth'" class="auth-section">
      <div class="auth-box glass" data-aos="zoom-in">
        <h2>Sauvegardez votre aventure 🌍</h2>
        <p class="auth-desc">Créez un compte pour ne pas perdre cet itinéraire sur mesure généré par l'IA.</p>
        
        <div class="auth-tabs">
          <button :class="{ active: authMode === 'register' }" @click="authMode = 'register'">Nouveau compte</button>
          <button :class="{ active: authMode === 'login' }" @click="authMode = 'login'">Connexion</button>
        </div>

        <form @submit.prevent="handleAuthSubmit" class="auth-form">
          <div v-if="authMode === 'register'" class="form-group">
            <label>Nom ou Pseudo (optionnel)</label>
            <input type="text" v-model="authForm.name" placeholder="Ex: Jean Dupont" />
          </div>
          <div class="form-group">
            <label>Email</label>
            <input type="email" v-model="authForm.email" required placeholder="contact@example.com" />
          </div>
          <div class="form-group">
            <label>Mot de passe</label>
            <input type="password" v-model="authForm.password" required placeholder="••••••••" />
          </div>
          
          <div v-if="authStore.error" class="error-msg">⚠️ {{ authStore.error }}</div>

          <button type="submit" class="btn-premium" :disabled="authStore.isLoading">
            <span v-if="!authStore.isLoading">{{ authMode === 'login' ? 'Se connecter' : 'Créer mon compte' }}</span>
            <span v-else class="spinning" style="display:inline-block; border-radius:50%; width: 20px; height: 20px; border:2px solid #ccc; border-top-color: black;"></span>
          </button>
          
          <div class="divider"><span>ou</span></div>
          
          <button type="button" class="btn-google" @click="handleGoogleAuth" :disabled="authStore.isLoading">
             Continuer avec Google
          </button>
        </form>
      </div>
    </section>

    <!-- Phase 2: Génération en cours -->
    <section v-if="currentPhase === 'generating'" class="generating-section">
      <div class="generating-container" data-aos="zoom-in">
        <div class="loader-animation">
          <div class="loading-spinner"></div>
        </div>
        <h2>Votre voyage se dessine...</h2>
        <p>Notre intelligence artificielle analyse vos préférences</p>
        <div class="generating-steps">
          <div 
            v-for="(step, index) in generatingSteps" 
            :key="index"
            class="step-item"
            :class="{ active: currentGeneratingStep >= index }"
          >
            <CheckCircle v-if="currentGeneratingStep > index" :size="20" color="var(--miwa-rivera)" />
            <Loader2 v-else :size="20" class="spinning" />
            <span>{{ step }}</span>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRouter } from 'vue-router';
import { CheckCircle, Loader2 } from 'lucide-vue-next';
import FlowContainer from '../components/FlowContainer.vue';
import { useTripStore } from '../store/tripStore';
import { useAuthStore } from '../store/authStore';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();
const tripStore = useTripStore();
const authStore = useAuthStore();

// États
const currentPhase = ref('flow'); // 'flow', 'auth', 'generating'
const progressPercent = ref(0);
const currentGeneratingStep = ref(0);
let pendingFlowData = null; // Stocke temporairement les réponses avant génération

// Auto scroll on phase change
watch(currentPhase, () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

const generatingSteps = [
  'Analyse de vos préférences',
  'Sélection des lieux d\'exception',
  'Optimisation de l\'itinéraire',
  'Finalisation de votre voyage'
];

const authMode = ref('register');
const authForm = ref({ name: '', email: '', password: '' });

// Methods
const updateProgress = (percent) => {
  progressPercent.value = percent;
};

const handleFlowComplete = async (flowData) => {
  pendingFlowData = flowData;
  if (authStore.isAuthenticated) {
    startGeneration();
  } else {
    currentPhase.value = 'auth'; // Redirection intermédiare
  }
};

const handleAuthSubmit = async () => {
  try {
    if (authMode.value === 'login') {
      await authStore.login(authForm.value.email, authForm.value.password);
    } else {
      await authStore.register(authForm.value.name, authForm.value.email, authForm.value.password);
    }
    // Auth réussi, on passe à la suite :
    startGeneration();
  } catch (error) {
    console.error("Auth Fail", error);
  }
};

const handleGoogleAuth = async () => {
  try {
    await authStore.loginWithGoogle();
    startGeneration();
  } catch (error) {
    console.error("Google Auth Fail", error);
  }
};

const generateTrip = async (flowData) => {
  try {
    // L'IA MiWa prend certaines valeurs par défaut ou en nombre
    const budgetMap = { 'economy': 800, 'comfort': 1500, 'premium': 3000, 'luxury': 5000 };
    const travelersMap = { 'solo': 1, 'couple': 2, 'family': 4, 'friends': 4 };

    tripStore.setTripParams({
      budget: budgetMap[flowData.budget] || 1500,
      duration: parseInt(flowData.duree) || 7,
      preferences: flowData.activites || [],
      travelers: travelersMap[flowData.profil] || 2,
      premium: flowData.style === 'premium' || flowData.style === 'luxury',
      accommodation: flowData.style || 'standard',
      intensity: flowData.rhythm || 'balanced',
      mobility: flowData.mobility || 'fixed',
    });

    // C'est Pinia qui fait l'appel POST /api/plan et conserve les résultats !
    await tripStore.generatePlan();
  } catch (error) {
    alert(`Désolé, une erreur est survenue : ${error.message || 'Erreur inconnue'}`);
    currentPhase.value = 'flow';
    throw error;
  }
};

const startGeneration = async () => {
  currentPhase.value = 'generating';
  
  // Animation visuelle fluide des étapes de génération
  const animPromise = async () => {
    for (let i = 0; i < generatingSteps.length; i++) {
        await new Promise(resolve => setTimeout(resolve, 800));
        currentGeneratingStep.value = i + 1;
    }
  };

  try {
    // On lance l'animation et l'appel réseau en parallèle
    await Promise.all([animPromise(), generateTrip(pendingFlowData)]);
    
    // Une fois terminé, on redirige vers le Planning (Design Premium)
    await new Promise(resolve => setTimeout(resolve, 500));
    router.push('/planning');
  } catch (error) {
    console.error(error);
  }
};

onMounted(() => {
  // Si un plan existe déjà dans le store (restauré depuis localStorage), 
  // on redirige directement vers le planning pour éviter de repasser par le flow.
  if (tripStore.hasPlan) {
    router.push('/planning');
    return;
  }
  
  AOS.init({
    duration: 1000,
    once: false
  });
});
</script>

<style scoped>
.experience-page {
  background-image: url('../assets/backgroundImg.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  min-height: 100vh;
  padding-top: 80px;
  position: relative;
}

/* Overlay global pour la lisibilité */
.experience-page::before {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.5); /* Overlay légèrement plus sombre pour le flow questions */
  z-index: 0;
}

/* On s'assure que le contenu est au-dessus de l'overlay */
.flow-section, .auth-section, .generating-section {
  position: relative;
  z-index: 1;
}

/* Auth Section */
.auth-section {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 80px 5%;
}

.auth-box {
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 20px;
  padding: 40px;
  max-width: 450px;
  width: 100%;
  color: white;
  text-align: center;
}

.auth-box h2 {
  font-size: 1.8rem;
  margin-bottom: 10px;
  font-weight: 700;
}

.auth-desc {
  font-size: 0.95rem;
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 25px;
}

.auth-tabs {
  display: flex;
  background: rgba(255,255,255,0.05);
  border-radius: 50px;
  margin-bottom: 25px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,0.1);
}

.auth-tabs button {
  flex: 1;
  background: transparent;
  color: rgba(255,255,255,0.6);
  border: none;
  padding: 12px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s;
}

.auth-tabs button.active {
  background: var(--miwa-rivera);
  color: white;
}

.auth-form .form-group {
  text-align: left;
  margin-bottom: 18px;
}

.auth-form label {
  display: block;
  font-size: 0.85rem;
  margin-bottom: 6px;
  color: rgba(255,255,255,0.9);
}

.auth-form input {
  width: 100%;
  padding: 12px 15px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: white;
}
.auth-form input:focus {
  outline: none;
  border-color: var(--miwa-rivera);
}

.auth-form input::placeholder {
  color: rgba(255, 255, 255, 0.3);
}

.btn-premium {
  width: 100%;
  background: white;
  color: black;
  border: none;
  padding: 15px;
  border-radius: 50px;
  font-weight: 700;
  font-size: 1rem;
  cursor: pointer;
  margin-top: 10px;
  transition: all 0.3s;
}
.btn-premium:hover:not(:disabled) {
  background: var(--miwa-rivera);
  color: white;
}

.btn-google {
  width: 100%;
  background: transparent;
  color: white;
  border: 2px solid white;
  padding: 14px;
  border-radius: 50px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
}
.btn-google:hover:not(:disabled) {
  background: rgba(255,255,255,0.1);
}

.divider {
  margin: 20px 0;
  display: flex;
  align-items: center;
  color: rgba(255,255,255,0.4);
  font-size: 0.85rem;
}
.divider::before, .divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: rgba(255,255,255,0.15);
}
.divider span {
  padding: 0 10px;
}
.error-msg {
  color: #ff8a8a;
  font-size: 0.85rem;
  margin-bottom: 15px;
  text-align: left;
}

/* Flow Section */
.flow-section {
  padding: 80px 8% 100px;
}

/* Generating Section */
.generating-section {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 80px 8%;
}

.generating-container {
  text-align: center;
  max-width: 600px;
}

.loader-animation {
  margin-bottom: 20px;
  display: flex;
  justify-content: center;
  width: 100%;
  max-width: 400px;
  margin-left: auto;
  margin-right: auto;
}

.generating-container h2 {
  font-size: 2.5rem;
  margin-bottom: 16px;
  color: #FFFFFF;
}

.generating-container p {
  font-size: 1.1rem;
  color: rgba(255, 255, 255, 0.85);
  margin-bottom: 40px;
}

.generating-steps {
  display: flex;
  flex-direction: column;
  gap: 20px;
  align-items: flex-start;
  text-align: left;
  background: rgba(255, 255, 255, 0.1);
  padding: 30px;
  border-radius: 20px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

@media (max-width: 600px) {
  .generating-section {
    padding: 40px 5%;
  }

  .generating-container h2 {
    font-size: 1.6rem;
  }
  
  .generating-container p {
    font-size: 1rem;
    margin-bottom: 30px;
  }
  
  .generating-steps {
    padding: 20px;
    width: 100%;
  }
  
  .step-item {
    font-size: 0.85rem;
    gap: 10px;
  }
}

.step-item {
  display: flex;
  align-items: center;
  gap: 15px;
  font-size: 1rem;
  color: var(--miwa-text-muted);
  opacity: 0.4;
  transition: all 0.3s ease;
}

.step-item.active {
  opacity: 1;
  color: var(--miwa-text-dark);
  font-weight: 600;
}

.spinning {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.loading-spinner {
  width: 60px;
  height: 60px;
  border: 4px solid var(--miwa-gray-100);
  border-top: 4px solid var(--miwa-turquoise);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>

