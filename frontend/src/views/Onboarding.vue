<template>
  <div class="onboarding-page">
    <div class="onboarding-container">
      <div class="onboarding-header">
        <MiwaLogo />
        <h1>Bienvenue sur MiWa</h1>
        <p>Découvrez les merveilles du Bénin à travers des expériences uniques</p>
      </div>
      
      <div class="onboarding-steps">
        <div 
          v-for="(step, index) in steps" 
          :key="index"
          class="step-card"
          :class="{ active: currentStep === index, completed: currentStep > index }"
        >
          <div class="step-number">{{ index + 1 }}</div>
          <div class="step-content">
            <h3>{{ step.title }}</h3>
            <p class="step-description">{{ step.description }}</p>
          </div>
        </div>
      </div>
      
      <div class="onboarding-actions">
        <button 
          v-if="currentStep > 0" 
          @click="previousStep" 
          class="btn-secondary"
        >
          Précédent
        </button>
        <button 
          @click="nextStep" 
          class="btn-premium"
          v-if="currentStep < steps.length - 1"
        >
          Suivant
        </button>
        <button 
          @click="completeOnboarding" 
          class="btn-premium"
          v-else
        >
          Commencer l'aventure
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import MiwaLogo from '../components/MiwaLogo.vue';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();
const currentStep = ref(0);

const steps = [
  {
    title: 'Explorez le Bénin',
    description: 'Découvrez des destinations authentiques et des expériences culturelles uniques'
  },
  {
    title: 'Personnalisez votre voyage',
    description: 'Créez un itinéraire sur mesure selon vos préférences et votre budget'
  },
  {
    title: 'Voyagez sereinement',
    description: 'Bénéficiez de notre accompagnement pour un voyage inoubliable'
  }
];

const previousStep = () => {
  if (currentStep.value > 0) {
    currentStep.value--;
  }
};

const nextStep = () => {
  if (currentStep.value < steps.length - 1) {
    currentStep.value++;
  }
};

const completeOnboarding = () => {
  localStorage.setItem('onboardingCompleted', 'true');
  router.push('/');
};

onMounted(() => {
  AOS.init({
    duration: 1000,
    once: false
  });
});
</script>

<style scoped>
.onboarding-page {
  min-height: 100vh;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.onboarding-container {
  max-width: 600px;
  width: 100%;
  text-align: center;
}

.onboarding-header {
  margin-bottom: 50px;
}

.onboarding-header h1 {
  color: white;
  font-size: 2.5rem;
  margin: 20px 0 10px;
}

.onboarding-header p {
  color: rgba(255, 255, 255, 0.9);
  font-size: 1.2rem;
}

.onboarding-steps {
  margin-bottom: 40px;
}

.step-card {
  background: rgba(255, 255, 255, 0.1);
  border: 2px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  padding: 30px;
  margin-bottom: 20px;
  display: flex;
  align-items: flex-start;
  gap: 20px;
  transition: all 0.3s ease;
}

.step-card.active {
  background: rgba(255, 255, 255, 0.2);
  border-color: white;
  transform: scale(1.02);
}

.step-card.completed {
  opacity: 0.7;
}

.step-number {
  width: 40px;
  height: 40px;
  background: white;
  color: var(--miwa-rivera);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  flex-shrink: 0;
}

.step-content {
  text-align: left;
}

.step-content h3 {
  color: white;
  margin: 0 0 10px 0;
  font-size: 1.3rem;
}

.step-description {
  font-size: 1.15rem;
  color: rgba(255, 255, 255, 0.9);
  line-height: 1.6;
  max-width: 500px;
  margin: 0 auto;
}

.onboarding-actions {
  display: flex;
  justify-content: center;
  gap: 20px;
}

.btn-secondary,
.btn-premium {
  padding: 15px 30px;
  border-radius: 50px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary {
  background: transparent;
  color: white;
  border: 2px solid white;
}

.btn-premium {
  background: white;
  color: var(--miwa-rivera);
  border: none;
}

.btn-premium:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}
</style>
