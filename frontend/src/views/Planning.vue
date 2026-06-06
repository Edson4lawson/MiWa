<template>
  <div class="planning-page">
    <!-- Background -->
    <div class="page-bg">
      <img src="../assets/backgroundImg.jpg" alt="Bénin" />
      <div class="bg-overlay"></div>
    </div>

    <div class="planning-container">

      <!-- ============ ÉTAT : PAS DE PLAN ============ -->
      <div v-if="!tripStore.hasPlan" class="empty-state" data-aos="fade-up">
        <div class="empty-icon">🗺️</div>
        <h1>Aucun itinéraire généré</h1>
        <p>Configurez votre voyage pour qu'on crée votre expérience sur mesure.</p>
        <button class="btn-primary" @click="router.push('/personalize-trip')">
          🤖 Créer mon itinéraire IA
        </button>
      </div>

      <!-- ============ ÉTAT : PLAN DISPONIBLE ============ -->
      <template v-else>

        <!-- En-tête du plan -->
        <div class="plan-header" data-aos="fade-down">
          <div class="plan-meta">
            <p class="plan-label">Itinéraire généré par MiWa AI</p>
            <h1>{{ tripStore.summary.base_zone }}, Bénin</h1>
            <div class="plan-badges">
              <span v-for="badge in tripStore.summary.badges" :key="badge" class="badge">
                {{ badge }}
              </span>
            </div>
          </div>
          <div class="plan-actions-top">
            <button class="btn-outline" @click="regenerate">
              🔄 Régénérer
            </button>
            <button class="btn-primary-sm" @click="router.push('/checkout')">
              Réserver → 
            </button>
          </div>
        </div>

        <!-- KPIs -->
        <div class="kpi-row" data-aos="fade-up" data-aos-delay="100">
          <div class="kpi-card">
            <span class="kpi-icon">📅</span>
            <div>
              <p class="kpi-label">Durée</p>
              <p class="kpi-value">{{ tripStore.summary.duration }} jours</p>
            </div>
          </div>
          <div class="kpi-card">
            <span class="kpi-icon">👥</span>
            <div>
              <p class="kpi-label">Voyageurs</p>
              <p class="kpi-value">{{ tripStore.summary.travelers }}</p>
            </div>
          </div>
          <div class="kpi-card">
            <span class="kpi-icon">💰</span>
            <div>
              <p class="kpi-label">Coût estimé</p>
              <p class="kpi-value">{{ Math.round(tripStore.summary.estimated_real_cost || tripStore.summary.estimated_cost || 0).toLocaleString() }} €</p>
            </div>
          </div>
          <div class="kpi-card">
            <span class="kpi-icon">⭐</span>
            <div>
              <p class="kpi-label">Satisfaction</p>
              <p class="kpi-value">{{ tripStore.summary.scores?.satisfaction_score || 95 }}/100</p>
            </div>
          </div>
          <div class="kpi-card">
            <span class="kpi-icon">💪</span>
            <div>
              <p class="kpi-label">Indice fatigue</p>
              <p class="kpi-value">{{ tripStore.summary.scores?.fatigue_index || 70 }}/100</p>
            </div>
          </div>
        </div>

        <!-- Layout principal : Itinéraire + Sidebar Budget -->
        <div class="plan-body">

          <!-- Itinéraire par jours -->
          <div class="itinerary-section" data-aos="fade-right">
            <h2 class="section-title">📋 Itinéraire jour par jour</h2>

            <!-- Carte interactive Leaflet -->
            <div class="map-wrapper" style="margin-bottom: 24px;">
              <MapLeaflet :days="tripStore.days" :active-day="activeDay" />
            </div>

            <div v-for="day in tripStore.days" :key="day.day" class="day-card">
              <div class="day-header" @click="toggleDay(day.day)">
                <div class="day-info">
                  <span class="day-number">Jour {{ day.day }}</span>
                  <span class="day-slot-count">{{ day.activities?.length || 0 }} activité(s)</span>
                </div>
                <div class="day-meta">
                  <span class="day-cost">{{ day.total_cost || 0 }} €</span>
                  <span class="day-time">{{ formatTime(day.estimated_time || 0) }}</span>
                  <span class="day-toggle">{{ expandedDays.includes(day.day) ? '▲' : '▼' }}</span>
                </div>
              </div>

              <div v-if="expandedDays.includes(day.day)" class="day-slots">
                <!-- Activités -->
                <div
                  v-for="(activity, i) in day.activities"
                  :key="i"
                  class="slot-item"
                >
                  <div class="slot-time-badge">{{ activity.time || '09:00' }}</div>
                  <div class="slot-content">
                    <div class="slot-header">
                      <h4>{{ activity.title }}</h4>
                      <span class="slot-city">📍 {{ activity.location }}</span>
                    </div>
                    <p v-if="activity.description" class="slot-desc">
                      {{ activity.description }}
                    </p>
                    <div class="slot-meta">
                      <span>⏱️ {{ activity.duration || 60 }} min</span>
                      <span>💰 {{ activity.price || 50 }} €</span>
                      <span>⭐ {{ activity.rating || 4.0 }}</span>
                    </div>
                  </div>
                </div>

                <!-- Hébergement du soir (Logique Nomade) -->
                <div v-if="day.accommodation" class="slot-item slot-accommodation">
                  <div class="slot-time-badge">20:00</div>
                  <div class="slot-content">
                    <div class="slot-header">
                      <h4>🏨 {{ day.accommodation.name }}</h4>
                      <span class="slot-city">📍 {{ day.accommodation.city }}</span>
                    </div>
                    <p class="slot-desc">Logement pour la nuit.</p>
                    <div class="slot-meta">
                      <span>🌙 Repos</span>
                      <span class="text-emerald-400 font-semibold">Inclus dans le forfait</span>
                    </div>
                  </div>
                </div>

                <div v-if="(!day.activities || day.activities.length === 0) && !day.accommodation" class="slot-empty">
                  <p>Aucune activité disponible pour ce jour selon vos préférences.</p>
                </div>
              </div>

            </div>
          </div>

          <!-- Sidebar : Budget + Hébergement -->
          <aside class="plan-sidebar" data-aos="fade-left">

            <!-- Hébergement de base -->
            <div class="sidebar-card">
              <h3>🏠 Hébergement</h3>
              <div v-if="tripStore.tripParams.accommodation === 'domicile' && !tripStore.tripParams.homeLocation" class="domicile-setup">
                <p class="setup-hint">Où se trouve votre domicile au Bénin ?</p>
                <div class="setup-input-group">
                  <input 
                    type="text" 
                    v-model="homeLocationInput" 
                    placeholder="Ex: Fidjrossè, Cotonou" 
                    class="setup-input"
                    @keyup.enter="updateHomeLocation"
                  />
                  <button 
                    @click="updateHomeLocation" 
                    class="btn-setup"
                    :disabled="tripStore.isLoading"
                  >
                    {{ tripStore.isLoading ? '...' : '✓' }}
                  </button>
                </div>
                <p class="setup-desc">L'IA optimisera vos trajets depuis ce lieu.</p>
              </div>
              <div v-else class="accommodation-info">
                <p class="acc-name">{{ getAccName(tripStore.summary.accommodation) }}</p>
                <p v-if="tripStore.tripParams.accommodation === 'domicile'" class="acc-location">📍 {{ tripStore.tripParams.homeLocation }}</p>
                <p v-else class="acc-location">📍 {{ tripStore.summary.base_zone }}</p>
                <p class="acc-comfort">{{ getAccComfort(tripStore.summary.accommodation) }}</p>
                <button 
                  v-if="tripStore.tripParams.accommodation === 'domicile'" 
                  @click="resetHomeLocation" 
                  class="btn-edit-home"
                >
                  Modifier l'adresse
                </button>
              </div>
            </div>

            <!-- Répartition budget -->
            <div class="sidebar-card">
              <h3>💸 Répartition du budget</h3>
              <div class="budget-chart">
                <div v-for="item in budgetItems" :key="item.label" class="budget-line">
                  <div class="budget-line-header">
                    <span>{{ item.icon }} {{ item.label }}</span>
                    <span class="budget-amount">{{ Math.round(item.value).toLocaleString() }} €</span>
                  </div>
                  <div class="budget-bar-track">
                    <div
                      class="budget-bar-fill"
                      :style="{ width: item.percent + '%', background: item.color }"
                    ></div>
                  </div>
                </div>
              </div>
              <div class="budget-total">
                <span>Total estimé</span>
                <strong>{{ Math.round(tripStore.summary.estimated_real_cost || tripStore.summary.estimated_cost || 0).toLocaleString() }} €</strong>
              </div>
            </div>

            <!-- CTA Réservation -->
            <div class="sidebar-card cta-card">
              <h3>Prêt à partir ?</h3>
              <p>Votre itinéraire est prêt. Finalisez votre réservation dès maintenant.</p>
              <button class="btn-primary full" @click="router.push('/checkout')">
                Réserver mon voyage 🎉
              </button>
              <div class="sidebar-actions">
                <button class="btn-link" @click="router.push('/personalize-trip')">
                  Modifier les paramètres
                </button>
                <button class="btn-link text-danger" @click="handleReset">
                  Recommencer de zéro
                </button>
              </div>
            </div>
          </aside>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useTripStore } from '../store/tripStore';
import AOS from 'aos';
import 'aos/dist/aos.css';
import MapLeaflet from '../components/MapLeaflet.vue';

const router = useRouter();
const tripStore = useTripStore();

// Jour actif sur la carte
const activeDay = ref(1);

// Jours ouverts dans l'accordéon (tous ouverts par défaut)
const expandedDays = ref([]);

const toggleDay = (dayNum) => {
  const idx = expandedDays.value.indexOf(dayNum);
  if (idx > -1) expandedDays.value.splice(idx, 1);
  else expandedDays.value.push(dayNum);
  activeDay.value = dayNum;
};

const formatTime = (minutes) => {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return h > 0 ? `${h}h${m > 0 ? m + 'min' : ''}` : `${m}min`;
};

const homeLocationInput = ref('');

const updateHomeLocation = async () => {
  if (!homeLocationInput.value.trim()) return;
  try {
    await tripStore.updateWithHomeLocation(homeLocationInput.value);
  } catch (error) {
    alert("Impossible de mettre à jour : " + error.message);
  }
};

const resetHomeLocation = () => {
  homeLocationInput.value = tripStore.tripParams.homeLocation;
  tripStore.tripParams.homeLocation = '';
};

const getAccName = (acc) => {
  if (tripStore.tripParams.accommodation === 'domicile') {
    return 'Votre Domicile Personnel';
  }
  if (!acc) return 'Hôtel à Cotonou';
  return acc.name || `Hôtel à ${tripStore.summary?.base_zone}`;
};

const getAccComfort = (acc) => {
  if (tripStore.tripParams.accommodation === 'domicile') {
    return '🏠 Sans frais d\'hébergement';
  }
  if (!acc) return '⭐ Confort';
  const level = acc.metadata?.comfort_level || acc.comfort_level || 'standard';
  const map = { luxury: '⭐ Luxe', standard: '🏠 Standard', budget: '💰 Économique' };
  return map[level] || level;
};

const budgetItems = computed(() => {
  const bd = tripStore.budgetBreakdown || {};
  const total = Object.values(bd).reduce((a, b) => a + Number(b || 0), 0) || 1;
  return [
    { label: 'Hébergement',  icon: '🏨', value: bd.accommodation || 0,   color: 'var(--miwa-rivera)', percent: ((bd.accommodation || 0) / total * 100).toFixed(0) },
    { label: 'Transport',    icon: '✈️', value: bd.transport || 0,        color: 'var(--miwa-emerald)', percent: ((bd.transport || 0) / total * 100).toFixed(0) },
    { label: 'Restauration', icon: '🍽️', value: bd.food || 0,             color: '#312E81', percent: ((bd.food || 0) / total * 100).toFixed(0) },
    { label: 'Activités',    icon: '🎭', value: bd.activities || 0,       color: '#10B981', percent: ((bd.activities || 0) / total * 100).toFixed(0) },
    { label: 'Réserve',      icon: '🛡️', value: bd.safety_margin || 0,    color: '#64748B', percent: ((bd.safety_margin || 0) / total * 100).toFixed(0) },
  ];
});

const handleReset = () => {
  if (confirm("Voulez-vous vraiment supprimer cet itinéraire et recommencer ?")) {
    tripStore.clearPlan();
    router.push('/experience');
  }
};

const regenerate = async () => {
  try {
    await tripStore.generatePlan();
  } catch {
    // erreur gérée dans le store
  }
};

onMounted(() => {
  AOS.init({ duration: 800, once: true });
  // Restaurer depuis localStorage si page rechargée
  tripStore.restoreFromStorage();
  // Ouvrir le premier jour par défaut
  if (tripStore.days.length > 0) {
    expandedDays.value = [1];
  }
});
</script>

<style scoped>
.planning-page {
  min-height: 100vh;
  position: relative;
  padding: 120px 20px 60px;
}

.page-bg {
  position: fixed;
  inset: 0;
  z-index: -1;
}
.page-bg img { width: 100%; height: 100%; object-fit: cover; }
.bg-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(160deg, rgba(0,0,0,0.6) 0%, rgba(26,26,26,0.75) 100%);
}

.planning-container {
  max-width: 1300px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

/* ---- Empty state ---- */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 60vh;
  text-align: center;
  color: white;
  gap: 20px;
}
.empty-icon { font-size: 5rem; }
.empty-state h1 { font-size: 2.2rem; color: white; }
.empty-state p { font-size: 1.1rem; color: rgba(255,255,255,0.7); max-width: 480px; }

/* ---- Plan Header ---- */
.plan-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 32px;
  gap: 20px;
  flex-wrap: wrap;
}
.plan-label {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.7);
  margin-bottom: 8px;
}
.plan-meta h1 { font-size: clamp(1.8rem, 3vw, 2.5rem); color: white; margin-bottom: 12px; }
.plan-badges { display: flex; gap: 8px; flex-wrap: wrap; }
.badge {
  padding: 5px 14px;
  border-radius: 50px;
  font-size: 0.78rem;
  font-weight: 700;
  background: rgba(16, 185, 129, 0.2);
  border: 1px solid rgba(16, 185, 129, 0.5);
  color: var(--miwa-emerald);
}
.plan-actions-top { display: flex; gap: 12px; align-items: center; flex-shrink: 0; }

/* ---- KPI Row ---- */
.kpi-row {
  display: flex;
  gap: 14px;
  margin-bottom: 32px;
  flex-wrap: wrap;
}
.kpi-card {
  flex: 1;
  min-width: 140px;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 14px;
  background: rgba(255,255,255,0.07);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 16px;
}
.kpi-icon { font-size: 1.8rem; flex-shrink: 0; }
.kpi-card > div { flex: 1; min-width: 0; }
.kpi-label { 
  font-size: 0.72rem; 
  color: rgba(255,255,255,0.55); 
  font-weight: 600; 
  text-transform: uppercase; 
  letter-spacing: 0.05em; 
  margin-bottom: 4px;
  line-height: 1.2;
}
.kpi-value { 
  font-size: 1.15rem; 
  font-weight: 700; 
  color: white; 
  word-break: break-word;
}

/* ---- Body Layout ---- */
.plan-body {
  display: flex;
  flex-direction: column;
  gap: 28px;
}

/* ---- Itinéraire ---- */

.section-title {
  font-size: 1.3rem;
  font-weight: 700;
  color: white;
  margin-bottom: 20px;
}

.day-card {
  background: rgba(255,255,255,0.06);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 18px;
  margin-bottom: 14px;
  overflow: hidden;
  transition: border-color 0.25s;
}
.day-card:hover { border-color: rgba(255,255,255,0.22); }

.day-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 17px 22px;
  cursor: pointer;
  user-select: none;
}
.day-info { display: flex; flex-direction: column; gap: 2px; }
.day-number { font-weight: 700; color: white; font-size: 1rem; }
.day-slot-count { font-size: 0.78rem; color: rgba(255,255,255,0.5); }
.day-meta { display: flex; align-items: center; gap: 16px; }
.day-cost { font-weight: 700; color: var(--miwa-emerald); }
.day-time { font-size: 0.82rem; color: rgba(255,255,255,0.55); }
.day-toggle { color: rgba(255,255,255,0.4); font-size: 0.75rem; }

.day-slots { border-top: 1px solid rgba(255,255,255,0.08); padding: 16px; display: flex; flex-direction: column; gap: 12px; }

.slot-item {
  display: flex;
  gap: 14px;
  padding: 14px 16px;
  background: rgba(255,255,255,0.05);
  border-radius: 12px;
  border-left: 3px solid transparent;
}
.slot-item.slot-accommodation { 
  border-left-color: var(--miwa-emerald); 
  background: rgba(16, 185, 129, 0.08); 
  border-radius: 12px;
}
.slot-matin    { border-left-color: #f59e0b; }
.slot-item.slot-midi     { border-left-color: #10b981; }
.slot-item.slot-aprsmidi { border-left-color: #6366f1; }
.slot-item.slot-apremail { border-left-color: #6366f1; }
.slot-item.slot-soir     { border-left-color: #ec4899; }

.slot-time-badge {
  font-size: 0.7rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 8px;
  background: rgba(255,255,255,0.1);
  color: rgba(255,255,255,0.7);
  text-align: center;
  white-space: nowrap;
  height: fit-content;
  margin-top: 2px;
  min-width: 60px;
}
.slot-content { flex: 1; }
.slot-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 6px; }
.slot-header h4 { font-size: 0.95rem; color: white; font-weight: 600; margin: 0; }
.slot-city { font-size: 0.75rem; color: rgba(255,255,255,0.5); white-space: nowrap; }
.slot-desc { font-size: 0.82rem; color: rgba(255,255,255,0.6); line-height: 1.5; margin-bottom: 8px; }
.slot-meta { display: flex; gap: 14px; font-size: 0.78rem; color: rgba(255,255,255,0.45); flex-wrap: wrap; }
.slot-empty { text-align: center; color: rgba(255,255,255,0.4); font-size: 0.9rem; padding: 12px; }

/* ---- Sidebar ---- */
.plan-sidebar { 
  display: contents; 
}
.sidebar-card {
  width: 100%;
}
.sidebar-card:nth-of-type(1),
.sidebar-card:nth-of-type(2) {
  order: 1;
}
.itinerary-section {
  order: 2;
}
.cta-card {
  order: 3;
}
.sidebar-card {
  background: rgba(255,255,255,0.07);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 18px;
  padding: 22px;
}
.sidebar-card h3 { font-size: 0.9rem; font-weight: 700; color: rgba(255,255,255,0.85); margin-bottom: 16px; }

.acc-name { font-weight: 700; color: white; margin-bottom: 4px; }
.acc-location { font-size: 0.82rem; color: rgba(255,255,255,0.55); margin-bottom: 4px; }
.acc-comfort { font-size: 0.82rem; color: var(--miwa-emerald); font-weight: 600; }

.budget-chart { display: flex; flex-direction: column; gap: 10px; margin-bottom: 16px; }
.budget-line { display: flex; flex-direction: column; gap: 5px; }
.budget-line-header { display: flex; justify-content: space-between; font-size: 0.8rem; color: rgba(255,255,255,0.65); }
.budget-amount { font-weight: 700; color: white; }
.budget-bar-track { height: 6px; background: rgba(255,255,255,0.1); border-radius: 10px; overflow: hidden; }
.budget-bar-fill { height: 100%; border-radius: 10px; transition: width 0.5s ease; }
.budget-total {
  display: flex; justify-content: space-between;
  padding-top: 14px;
  border-top: 1px solid rgba(255,255,255,0.1);
  font-size: 0.9rem;
  color: rgba(255,255,255,0.6);
}
.budget-total strong { color: white; font-size: 1.1rem; }

.cta-card { text-align: center; }
.cta-card p { font-size: 0.82rem; color: rgba(255,255,255,0.6); margin-bottom: 16px; line-height: 1.5; }

/* Domicile Setup */
.domicile-setup {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.setup-hint {
  font-size: 0.85rem;
  color: #fff;
  font-weight: 600;
}
.setup-input-group {
  display: flex;
  gap: 8px;
}
.setup-input {
  flex: 1;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 12px;
  padding: 10px 14px;
  color: white;
  font-size: 0.9rem;
  outline: none;
  transition: border-color 0.3s;
}
.setup-input:focus {
  border-color: var(--miwa-rivera);
}
.btn-setup {
  background: var(--miwa-rivera);
  color: white;
  border: none;
  border-radius: 12px;
  width: 42px;
  cursor: pointer;
  font-weight: bold;
  transition: transform 0.2s;
}
.btn-setup:hover:not(:disabled) {
  transform: scale(1.05);
}
.setup-desc {
  font-size: 0.75rem;
  color: rgba(255, 255, 255, 0.5);
  font-style: italic;
}
.btn-edit-home {
  margin-top: 10px;
  background: none;
  border: none;
  color: var(--miwa-rivera);
  font-size: 0.75rem;
  font-weight: 600;
  text-decoration: underline;
  cursor: pointer;
}

/* ---- Buttons ---- */
.btn-primary {
  padding: 14px 28px;
  background: var(--miwa-rivera);
  color: white; border: none;
  border-radius: 50px;
  font-weight: 700; cursor: pointer;
  transition: all 0.3s;
  box-shadow: 0 6px 20px rgba(217,131,36,0.35);
}
.btn-primary:hover { transform: translateY(-2px); background: var(--miwa-rivera-dark); }
.btn-primary.full { width:15rem; height: 70px; margin-bottom: 10px; }
.btn-primary-sm {
  padding: 10px 20px;
  background: var(--miwa-rivera);
  color: white; border: none;
  border-radius: 50px;
  font-weight: 600; font-size: 0.9rem;
  cursor: pointer; transition: all 0.3s;
}
.btn-primary-sm:hover { background: var(--miwa-rivera-dark); transform: translateY(-1px); }
.btn-outline {
  padding: 10px 20px;
  border: 1.5px solid rgba(255,255,255,0.3);
  border-radius: 50px;
  background: transparent;
  color: rgba(255,255,255,0.8);
  font-weight: 600; font-size: 0.9rem;
  cursor: pointer; transition: all 0.25s;
}
.btn-outline:hover { border-color: white; color: white; }
.btn-link {
  background: none; border: none;
  color: rgba(255,255,255,0.5);
  cursor: pointer; font-size: 0.82rem;
  text-decoration: underline;
  padding: 6px;
  width: 100%;
}
.btn-link:hover { color: rgba(255,255,255,0.9); }
.sidebar-actions {
  display: flex;
  flex-direction: column;
  gap: 5px;
  margin-top: 5px;
}
.text-danger {
  color: #ef4444 !important;
}
.text-danger:hover {
  color: #fca5a5 !important;
}

@media (max-width: 900px) {
  .kpi-row { gap: 10px; }
  .kpi-card { 
    min-width: calc(33.333% - 10px); 
    padding: 14px 12px; 
    gap: 10px; 
  }
  .kpi-icon { font-size: 1.5rem; }
  .kpi-label { font-size: 0.65rem; }
  .kpi-value { font-size: 1rem; }
}

@media (max-width: 600px) {
  .kpi-card { 
    min-width: calc(50% - 10px); 
  }
}
</style>
