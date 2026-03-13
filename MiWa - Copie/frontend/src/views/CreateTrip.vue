<template>
  <div class="create-trip-page">
    <!-- Background -->
    <div class="page-bg">
      <img src="../assets/backgroundImg.jpg" alt="Bénin" />
      <div class="bg-overlay"></div>
    </div>

    <div class="create-trip-container">
      <!-- Phase 1: Formulaire Standard -->
      <template v-if="!showAuth">
        <!-- Header -->
        <div class="page-header" data-aos="fade-down">
          <p class="page-label">Configuration</p>
          <h1>Votre voyage sur mesure</h1>
          <p class="page-sub">Notre IA va générer un itinéraire personnalisé en quelques secondes.</p>
        </div>

        <!-- Formulaire -->
        <form class="trip-form glass" @submit.prevent="handleGenerateRequest" data-aos="fade-up">

          <!-- Ligne 1 : Destination + Durée -->
          <div class="form-row">
            <div class="form-group">
              <label for="destination">
                <span class="label-icon">📍</span> Destination
              </label>
              <select id="destination" v-model="params.destination">
                <option value="benin">Bénin 🇧🇯</option>
                <option value="togo" disabled>Togo (bientôt)</option>
                <option value="burkina" disabled>Burkina Faso (bientôt)</option>
              </select>
            </div>

            <div class="form-group">
              <label for="duration">
                <span class="label-icon">📅</span> Durée
                <strong class="value-badge">{{ params.duration }} jours</strong>
              </label>
              <input
                id="duration"
                type="range"
                v-model.number="params.duration"
                min="3" max="21" step="1"
                class="range-input"
              />
              <div class="range-labels">
                <span>3 jours</span><span>21 jours</span>
              </div>
            </div>
          </div>

          <!-- Ligne 2 : Budget + Voyageurs -->
          <div class="form-row">
            <div class="form-group">
              <label for="budget">
                <span class="label-icon">💰</span> Budget total
                <strong class="value-badge">{{ params.budget.toLocaleString() }} €</strong>
              </label>
              <input
                id="budget"
                type="range"
                v-model.number="params.budget"
                min="500" max="10000" step="100"
                class="range-input"
              />
              <div class="range-labels">
                <span>500 €</span><span>10 000 €</span>
              </div>
            </div>

            <div class="form-group">
              <label for="travelers">
                <span class="label-icon">👥</span> Voyageurs
              </label>
              <div class="counter-control">
                <button type="button" class="counter-btn" @click="params.travelers = Math.max(1, params.travelers - 1)">−</button>
                <span class="counter-value">{{ params.travelers }}</span>
                <button type="button" class="counter-btn" @click="params.travelers = Math.min(20, params.travelers + 1)">+</button>
              </div>
            </div>
          </div>

          <!-- Ligne 3 : Intensité + Premium -->
          <div class="form-row">
            <div class="form-group">
              <label><span class="label-icon">⚡</span> Intensité du voyage</label>
              <div class="intensity-group">
                <label
                  v-for="opt in intensityOptions"
                  :key="opt.value"
                  class="intensity-chip"
                  :class="{ active: params.intensity === opt.value }"
                >
                  <input type="radio" :value="opt.value" v-model="params.intensity" />
                  {{ opt.icon }} {{ opt.label }}
                </label>
              </div>
            </div>

            <div class="form-group premium-toggle-group">
              <label><span class="label-icon">✨</span> Mode Premium</label>
              <div class="toggle-row">
                <button
                  type="button"
                  class="toggle-btn"
                  :class="{ active: params.premium }"
                  @click="params.premium = !params.premium"
                >
                  <span class="toggle-knob"></span>
                </button>
                <span class="toggle-label">
                  {{ params.premium ? 'Activé — Hôtels 4★+, services haut de gamme' : 'Désactivé — Rapport qualité/prix optimal' }}
                </span>
              </div>
            </div>
          </div>

          <!-- Préférences -->
          <div class="form-group full-width">
            <label><span class="label-icon">🎯</span> Vos centres d'intérêt</label>
            <div class="prefs-grid">
              <label
                v-for="pref in preferenceOptions"
                :key="pref.value"
                class="pref-chip"
                :class="{ active: params.preferences.includes(pref.value) }"
                @click="togglePref(pref.value)"
              >
                {{ pref.icon }} {{ pref.label }}
              </label>
            </div>
            <p v-if="params.preferences.length === 0" class="pref-hint">
              Sélectionnez au moins un centre d'intérêt
            </p>
          </div>

          <!-- Résumé du budget -->
          <div class="budget-preview glass-inner">
            <h3>📊 Répartition budgétaire estimée</h3>
            <div class="budget-bars">
              <div v-for="item in budgetPreview" :key="item.label" class="budget-bar-item">
                <div class="bar-header">
                  <span>{{ item.icon }} {{ item.label }}</span>
                  <span class="bar-amount">{{ item.amount.toLocaleString() }} €</span>
                </div>
                <div class="bar-track">
                  <div class="bar-fill" :style="{ width: item.percent + '%', background: item.color }"></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Erreur -->
          <div v-if="tripStore.error" class="error-banner">
            <span>⚠️ {{ tripStore.error }}</span>
            <button type="button" @click="tripStore.error = null">✕</button>
          </div>

          <!-- Submit -->
          <div class="form-footer">
            <button type="button" class="btn-secondary" @click="goBack">
              ← Retour
            </button>
            <button
              type="submit"
              class="btn-generate"
              :disabled="!canGenerate || tripStore.isLoading"
            >
              <span v-if="!tripStore.isLoading">
                🤖 Générer mon itinéraire IA
              </span>
              <span v-else class="loading-text">
                <span class="spinner"></span>
                Génération en cours…
              </span>
            </button>
          </div>
        </form>
      </template>

      <!-- Phase 2: Authentification -->
      <section v-else class="auth-box-container">
        <div class="auth-box glass-premium" data-aos="zoom-in">
          <h2>Presque prêt... 🌍</h2>
          <p>Créez un compte ou connectez-vous pour générer et sauvegarder votre itinéraire.</p>
          
          <div class="auth-tabs">
            <button :class="{ active: authMode === 'register' }" @click="authMode = 'register'">S'inscrire</button>
            <button :class="{ active: authMode === 'login' }" @click="authMode = 'login'">Connexion</button>
          </div>

          <form @submit.prevent="handleAuthSubmit" class="auth-form-inner">
            <div v-if="authMode === 'register'" class="form-group-auth">
              <label>Nom</label>
              <input type="text" v-model="authForm.name" placeholder="John" />
            </div>
            <div class="form-group-auth">
              <label>Email</label>
              <input type="email" v-model="authForm.email" required placeholder="contact@example.com" />
            </div>
            <div class="form-group-auth">
              <label>Mot de passe</label>
              <input type="password" v-model="authForm.password" required placeholder="••••••••" />
            </div>
            <p v-if="authStore.error" class="error-msg-auth">{{ authStore.error }}</p>
            <button type="submit" class="btn-generate w-full mt-4" :disabled="authStore.isLoading">
               {{ authMode === 'register' ? 'Créer mon compte' : 'Se connecter' }}
            </button>
          </form>
          <div class="divider"><span>ou</span></div>
          <button type="button" class="btn-google-auth w-full text-white" @click="handleGoogleAuth">Continuer avec Google</button>
          <button type="button" class="btn-back-auth" @click="showAuth = false">← Retour au formulaire</button>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useTripStore } from '../store/tripStore';
import { useAuthStore } from '../store/authStore';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();
const tripStore = useTripStore();
const authStore = useAuthStore();

// États
const params = ref({ ...tripStore.tripParams });
const showAuth = ref(false);
const authMode = ref('register');
const authForm = ref({ name: '', email: '', password: '' });

const intensityOptions = [
  { value: 'calm',     icon: '😌', label: 'Calme' },
  { value: 'balanced', icon: '🙂', label: 'Équilibré' },
  { value: 'high',     icon: '🚀', label: 'Intensif' },
];

const preferenceOptions = [
  { value: 'culture',   icon: '🏛️', label: 'Culture' },
  { value: 'nature',    icon: '🌿', label: 'Nature' },
  { value: 'beach',     icon: '🏖️', label: 'Plage' },
  { value: 'adventure', icon: '🧗', label: 'Aventure' },
  { value: 'history',   icon: '📜', label: 'Histoire' },
  { value: 'food',      icon: '🍽️', label: 'Gastronomie' },
  { value: 'religion',  icon: '🕌', label: 'Spiritualité' },
  { value: 'luxury',    icon: '💎', label: 'Luxe' },
];

const togglePref = (value) => {
  const idx = params.value.preferences.indexOf(value);
  if (idx > -1) params.value.preferences.splice(idx, 1);
  else params.value.preferences.push(value);
};

const budgetPreview = computed(() => {
  const total = params.value.budget;
  const margin = total * 0.10;
  const usable = total - margin;
  const ratios = params.value.premium
    ? { accommodation: 0.45, transport: 0.20, food: 0.15, activities: 0.20 }
    : { accommodation: 0.30, transport: 0.25, food: 0.25, activities: 0.20 };

  return [
    { label: 'Hébergement',  icon: '🏨', color: '#D98324', amount: Math.round(usable * ratios.accommodation), percent: ratios.accommodation * 100 },
    { label: 'Transport',    icon: '✈️', color: '#9B7EBD', amount: Math.round(usable * ratios.transport),    percent: ratios.transport * 100 },
    { label: 'Restauration', icon: '🍽️', color: '#4CAF50', amount: Math.round(usable * ratios.food),         percent: ratios.food * 100 },
    { label: 'Activités',    icon: '🎭', color: '#2196F3', amount: Math.round(usable * ratios.activities),   percent: ratios.activities * 100 },
    { label: 'Réserve',      icon: '🛡️', color: '#607D8B', amount: Math.round(margin),                      percent: 10 },
  ];
});

const canGenerate = computed(() => params.value.preferences.length > 0);

const handleGenerateRequest = async () => {
  if (!canGenerate.value) return;
  if (authStore.isAuthenticated) {
    handleGenerate();
  } else {
    showAuth.value = true;
  }
};

const handleAuthSubmit = async () => {
  try {
    if (authMode.value === 'login') {
      await authStore.login(authForm.value.email, authForm.value.password);
    } else {
      await authStore.register(authForm.value.name, authForm.value.email, authForm.value.password);
    }
    showAuth.value = false;
    handleGenerate();
  } catch (err) {
    console.error(err);
  }
};

const handleGoogleAuth = async () => {
  try {
    await authStore.loginWithGoogle();
    showAuth.value = false;
    handleGenerate();
  } catch (err) {
    console.error(err);
  }
};

const handleGenerate = async () => {
  tripStore.setTripParams(params.value);
  try {
    await tripStore.generatePlan();
    router.push('/planning');
  } catch {
    // L'erreur est déjà dans tripStore.error
  }
};

const goBack = () => router.push('/personalize-trip');

onMounted(() => {
  AOS.init({ duration: 800, once: true });
});
</script>

<style scoped>
.create-trip-page {
  min-height: 100vh;
  position: relative;
  padding: 90px 20px 60px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.page-bg {
  position: fixed;
  inset: 0;
  z-index: -1;
}
.page-bg img {
  width: 100%; height: 100%;
  object-fit: cover;
}
.bg-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(160deg, rgba(0,0,0,0.55) 0%, rgba(26,26,26,0.7) 100%);
}

.create-trip-container {
  width: 100%;
  max-width: 900px;
  position: relative;
  z-index: 1;
}

/* Header */
.page-header {
  text-align: center;
  margin-bottom: 40px;
  color: white;
}
.page-label {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  color: var(--miwa-rivera);
  margin-bottom: 12px;
}
.page-header h1 {
  font-size: clamp(2rem, 4vw, 2.8rem);
  color: white;
  margin-bottom: 10px;
}
.page-sub {
  font-size: 1.05rem;
  color: rgba(255,255,255,0.75);
}

/* Formulaire */
.trip-form {
  padding: 40px;
  display: flex;
  flex-direction: column;
  gap: 32px;
  background: rgba(255,255,255,0.07);
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 24px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.form-group.full-width {
  grid-column: 1 / -1;
}

label {
  font-size: 0.9rem;
  font-weight: 600;
  color: rgba(255,255,255,0.9);
  display: flex;
  align-items: center;
  gap: 8px;
}
.label-icon { font-size: 1.1rem; }
.value-badge {
  margin-left: auto;
  font-size: 0.95rem;
  color: var(--miwa-rivera);
  font-weight: 700;
}

select {
  background: rgba(255,255,255,0.1);
  border: 1.5px solid rgba(255,255,255,0.2);
  border-radius: 12px;
  padding: 12px 16px;
  color: white;
  font-size: 1rem;
}
select:focus { outline: none; border-color: var(--miwa-rivera); }
select option { background: #1a1a1a; }

/* Range */
.range-input {
  width: 100%;
  accent-color: var(--miwa-rivera);
  cursor: pointer;
  height: 6px;
}
.range-labels {
  display: flex;
  justify-content: space-between;
  font-size: 0.75rem;
  color: rgba(255,255,255,0.5);
}

/* Counter */
.counter-control {
  display: flex;
  align-items: center;
  gap: 16px;
  background: rgba(255,255,255,0.1);
  border: 1.5px solid rgba(255,255,255,0.2);
  border-radius: 12px;
  padding: 10px 16px;
  width: fit-content;
}
.counter-btn {
  background: rgba(255,255,255,0.15);
  border: none;
  color: white;
  width: 32px; height: 32px;
  border-radius: 8px;
  font-size: 1.2rem;
  cursor: pointer;
  display: flex; align-items: center; justify-content: center;
}
.counter-btn:hover { background: var(--miwa-rivera); }
.counter-value {
  font-size: 1.3rem;
  font-weight: 700;
  color: white;
  min-width: 24px;
  text-align: center;
}

/* Intensité */
.intensity-group {
  display: flex;
  gap: 10px;
}
.intensity-chip {
  flex: 1;
  text-align: center;
  padding: 12px 8px;
  border-radius: 12px;
  border: 1.5px solid rgba(255,255,255,0.2);
  color: rgba(255,255,255,0.7);
  cursor: pointer;
  font-size: 0.85rem;
  font-weight: 600;
  background: rgba(255,255,255,0.06);
}
.intensity-chip input { display: none; }
.intensity-chip.active {
  background: rgba(217, 131, 36, 0.25);
  border-color: var(--miwa-rivera);
  color: white;
}

/* Toggle Premium */
.premium-toggle-group { justify-content: center; }
.toggle-row {
  display: flex;
  align-items: center;
  gap: 14px;
}
.toggle-btn {
  width: 52px; height: 28px;
  background: rgba(255,255,255,0.15);
  border: 1.5px solid rgba(255,255,255,0.3);
  border-radius: 20px;
  cursor: pointer;
  position: relative;
}
.toggle-btn.active {
  background: var(--miwa-rivera);
  border-color: var(--miwa-rivera);
}
.toggle-knob {
  position: absolute;
  top: 3px; left: 3px;
  width: 20px; height: 20px;
  background: white;
  border-radius: 50%;
  transition: transform 0.3s;
}
.toggle-btn.active .toggle-knob { transform: translateX(24px); }
.toggle-label { font-size: 0.82rem; color: rgba(255,255,255,0.7); }

/* Préférences */
.prefs-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.pref-chip {
  padding: 10px 18px;
  border-radius: 50px;
  border: 1.5px solid rgba(255,255,255,0.2);
  color: rgba(255,255,255,0.7);
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  background: rgba(255,255,255,0.06);
}
.pref-chip.active {
  background: rgba(217, 131, 36, 0.25);
  border-color: var(--miwa-rivera);
  color: white;
}

/* Auth section specifics */
.auth-box-container {
  display: flex;
  justify-content: center;
  padding-top: 20px;
}
.auth-box {
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.15);
  border-radius: 20px;
  padding: 40px;
  max-width: 450px;
  width: 100%;
  color: white;
  text-align: center;
}
.auth-box h2 { font-size: 1.8rem; margin-bottom: 10px; }
.auth-tabs { display: flex; background: rgba(255,255,255,0.05); border-radius: 50px; margin-bottom: 25px; overflow: hidden; border: 1px solid rgba(255,255,255,0.1); }
.auth-tabs button { flex: 1; background: transparent; color: rgba(255,255,255,0.6); border: none; padding: 12px; cursor: pointer; font-weight: 600; }
.auth-tabs button.active { background: var(--miwa-rivera); color: white; }
.form-group-auth { text-align: left; margin-bottom: 15px; }
.form-group-auth input { width: 100%; padding: 12px; border-radius: 12px; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.2); color: white; }
.btn-google-auth { background: transparent; border: 2px solid white; padding: 12px; border-radius: 50px; margin-top: 10px; cursor: pointer; }
.btn-back-auth { background: none; border: none; color: rgba(255,255,255,0.5); margin-top: 20px; cursor: pointer; }
.w-full { width: 100%; }
.mt-4 { margin-top: 1rem; }
.divider { margin: 20px 0; display: flex; align-items: center; color: rgba(255,255,255,0.4); }
.divider::before, .divider::after { content: ''; flex: 1; height: 1px; background: rgba(255,255,255,0.15); }
.divider span { padding: 0 10px; }

/* Budget preview */
.budget-preview {
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 16px;
  padding: 24px;
}
.budget-preview h3 { font-size: 0.95rem; color: rgba(255,255,255,0.85); margin-bottom: 18px; }
.budget-bars { display: flex; flex-direction: column; gap: 12px; }
.budget-bar-item { display: flex; flex-direction: column; gap: 5px; }
.bar-header { display: flex; justify-content: space-between; font-size: 0.82rem; color: rgba(255,255,255,0.7); }
.bar-amount { font-weight: 700; color: white; }
.bar-track { height: 7px; background: rgba(255,255,255,0.1); border-radius: 10px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 10px; transition: width 0.5s ease; }

/* Footer */
.form-footer { display: flex; justify-content: space-between; align-items: center; gap: 20px; }
.btn-secondary { padding: 14px 28px; border: 1.5px solid rgba(255,255,255,0.3); border-radius: 50px; background: transparent; color: rgba(255,255,255,0.8); font-weight: 600; cursor: pointer; }
.btn-generate { flex: 1; max-width: 380px; padding: 16px 32px; border-radius: 50px; background: var(--miwa-rivera); color: white; border: none; font-weight: 700; cursor: pointer; }

@media (max-width: 700px) {
  .trip-form { padding: 24px 16px; }
  .form-row { grid-template-columns: 1fr; }
  .form-footer { flex-direction: column; }
  .btn-generate { max-width: 100%; width: 100%; }
}
</style>
