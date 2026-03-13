<template>
  <div class="checkout-page">
    <!-- Background image and overlay -->
    <div class="page-bg">
      <img src="../assets/backgroundImg.jpg" alt="Bénin" />
      <div class="bg-overlay"></div>
    </div>

    <div class="checkout-container" data-aos="fade-up">
      <div class="page-header">
        <p class="page-label">Dernière étape</p>
        <h1>Finaliser votre réservation</h1>
      </div>
      
      <div class="checkout-content">
        <!-- Récapitulatif -->
        <div class="trip-summary glass-panel">
          <h2>Récapitulatif de votre voyage</h2>
          
          <div v-if="tripStore.hasPlan" class="summary-details">
            <div class="summary-hero">
               <h3>Voyage à {{ tripStore.summary.base_zone }}</h3>
               <div class="badges">
                  <span v-for="badge in (tripStore.summary.badges || [])" :key="badge" class="badge">
                    {{ badge }}
                  </span>
               </div>
            </div>

            <div class="summary-stats">
              <div class="stat-item">
                <span class="stat-icon">📅</span>
                <div>
                  <p class="stat-label">Durée</p>
                  <p class="stat-value">{{ tripStore.summary.duration }} jours</p>
                </div>
              </div>
              <div class="stat-item">
                <span class="stat-icon">👥</span>
                <div>
                  <p class="stat-label">Voyageurs</p>
                  <p class="stat-value">{{ tripStore.summary.travelers }}</p>
                </div>
              </div>
              <div class="stat-item highlight">
                <span class="stat-icon">💰</span>
                <div>
                  <p class="stat-label">Budget global estimé</p>
                  <p class="stat-value">{{ Math.round(tripStore.summary.estimated_real_cost).toLocaleString() }} €</p>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="summary-details empty">
            <p>Aucun itinéraire en cours.</p>
            <button class="btn-outline" @click="router.push('/create-trip')">Retour à la création</button>
          </div>
        </div>
        
        <!-- Paiement -->
        <div class="payment-form glass-panel">
          <h2>Informations de facturation</h2>
          <form @submit.prevent="processPayment">
            <div class="form-row">
               <div class="form-group">
                 <label>Nom complet</label>
                 <input type="text" v-model="formData.name" placeholder="Ex: Jean Dupont" required />
               </div>
               <div class="form-group">
                 <label>Email</label>
                 <input type="email" v-model="formData.email" placeholder="jean@example.com" required />
               </div>
            </div>
            
            <div class="form-group">
              <label>Mode de paiement</label>
              <div class="payment-methods">
                <label class="method-card" :class="{ active: formData.method === 'fedapay' }">
                  <input type="radio" value="fedapay" v-model="formData.method" />
                  Payer avec FedaPay (Mobile Money / CB)
                </label>
              </div>
            </div>

            <button type="submit" class="btn-premium" :disabled="!tripStore.hasPlan">
              <span class="lock-icon">🔒</span> Confirmer & Payer
            </button>
            <p class="secure-text">Paiement 100% sécurisé via FedaPay</p>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useTripStore } from '../store/tripStore';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();
const tripStore = useTripStore();

const formData = ref({
  name: '',
  email: '',
  method: 'fedapay'
});

const processPayment = () => {
  console.log('Processing payment:', formData.value);
  // Ici nous intégrerons l'API FedaPay
  alert('Simulation: Initialisation du paiement FedaPay en cours...');
};

onMounted(() => {
  AOS.init({ duration: 800, once: true });
  tripStore.restoreFromStorage();
});
</script>

<style scoped>
.checkout-page {
  min-height: 100vh;
  position: relative;
  padding: 100px 20px 60px;
  display: flex;
  justify-content: center;
}

/* Background & Overlay */
.page-bg {
  position: fixed;
  inset: 0;
  z-index: -1;
}
.page-bg img { width: 100%; height: 100%; object-fit: cover; }
.bg-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(160deg, rgba(0,0,0,0.6) 0%, rgba(26,26,26,0.85) 100%);
}

.checkout-container {
  width: 100%;
  max-width: 1100px;
  position: relative;
  z-index: 1;
}

.page-header {
  text-align: center;
  margin-bottom: 40px;
}
.page-label {
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: var(--miwa-rivera);
  margin-bottom: 12px;
}
.page-header h1 {
  font-size: clamp(2rem, 4vw, 2.8rem);
  color: white;
}

.checkout-content {
  display: grid;
  grid-template-columns: 1fr 1.1fr;
  gap: 30px;
  align-items: start;
}

/* Panneaux Glassmorphism */
.glass-panel {
  background: rgba(255,255,255,0.05);
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 24px;
  padding: 35px;
}

.glass-panel h2 {
  font-size: 1.3rem;
  color: white;
  margin-bottom: 25px;
  font-weight: 700;
  border-bottom: 1px solid rgba(255,255,255,0.1);
  padding-bottom: 15px;
}

/* Récapitulatif */
.summary-details {
  display: flex;
  flex-direction: column;
  gap: 25px;
}
.summary-hero h3 {
  font-size: 1.5rem;
  color: white;
  margin-bottom: 10px;
}
.badges { display: flex; gap: 8px; flex-wrap: wrap; }
.badge {
  padding: 4px 12px;
  border-radius: 50px;
  font-size: 0.75rem;
  font-weight: 700;
  background: rgba(217,131,36,0.15);
  border: 1px solid rgba(217,131,36,0.4);
  color: var(--miwa-rivera);
}

.summary-stats {
  display: flex;
  flex-direction: column;
  gap: 15px;
}
.stat-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  background: rgba(255,255,255,0.03);
  border-radius: 12px;
  border: 1px solid rgba(255,255,255,0.05);
}
.stat-item.highlight {
  background: rgba(217,131,36,0.08);
  border-color: rgba(217,131,36,0.3);
}
.stat-icon { font-size: 1.5rem; }
.stat-label { font-size: 0.8rem; color: rgba(255,255,255,0.6); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px; }
.stat-value { font-size: 1.1rem; color: white; font-weight: 700; }
.highlight .stat-value { color: var(--miwa-rivera); font-size: 1.3rem; }

/* Formulaire */
.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
  margin-bottom: 20px;
}
.form-group {
  margin-bottom: 20px;
}
.form-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 600;
  font-size: 0.9rem;
  color: rgba(255,255,255,0.9);
}
.form-group input {
  width: 100%;
  padding: 14px 16px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 12px;
  color: white;
  font-size: 1rem;
  transition: all 0.3s;
}
.form-group input:focus {
  outline: none;
  border-color: var(--miwa-rivera);
  background: rgba(255,255,255,0.1);
}
.form-group input::placeholder {
  color: rgba(255,255,255,0.3);
}

/* Methodes de paiement */
.payment-methods {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.method-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 16px;
  background: rgba(255,255,255,0.05);
  border: 1.5px solid rgba(255,255,255,0.15);
  border-radius: 12px;
  cursor: pointer;
  color: white;
  font-weight: 600;
  transition: all 0.3s;
}
.method-card.active {
  background: rgba(217,131,36,0.15);
  border-color: var(--miwa-rivera);
}
.method-card input { display: none; }

/* Boutons */
.btn-premium {
  width: 100%;
  padding: 18px;
  background: var(--miwa-rivera);
  color: white;
  border: none;
  border-radius: 12px;
  font-weight: 700;
  font-size: 1.05rem;
  cursor: pointer;
  margin-top: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  transition: all 0.3s;
  box-shadow: 0 8px 24px rgba(217,131,36,0.3);
}
.btn-premium:hover:not(:disabled) {
  transform: translateY(-2px);
  background: var(--miwa-rivera-dark);
  box-shadow: 0 12px 30px rgba(217,131,36,0.4);
}
.btn-premium:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
.secure-text {
  text-align: center;
  font-size: 0.8rem;
  color: rgba(255,255,255,0.5);
  margin-top: 15px;
}

.btn-outline {
  padding: 10px 20px;
  border: 1px solid rgba(255,255,255,0.3);
  background: transparent;
  color: white;
  border-radius: 8px;
  cursor: pointer;
}

@media (max-width: 850px) {
  .checkout-content {
    grid-template-columns: 1fr;
  }
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
