<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-12 pb-12">
    <!-- Page Header -->
    <div class="flex items-center justify-between mb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Vue d'ensemble</h1>
        <p class="text-[15px] text-[var(--neutral-500)] mt-2">Performance système et métriques clés</p>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-sm text-[var(--neutral-500)]">Dernière mise à jour: {{ lastUpdate }}</span>
        <BaseButton variant="icon" @click="refreshData" :class="{ 'animate-spin': refreshing }">
          <RefreshCw :size="16" />
        </BaseButton>
        <BaseButton variant="primary" @click="exportReport">
          <template #icon-left><Download :size="16" /></template>
          Rapport
        </BaseButton>
      </div>
    </div>

    <!-- KPI Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10">
      <AdminKpiCard
        v-for="kpi in kpis"
        :key="kpi.id"
        :title="kpi.title"
        :value="kpi.value"
        :change="kpi.change"
        :trend="kpi.trend"
        :icon="kpi.icon"
        :icon-bg-class="kpi.iconBg"
        :icon-color-class="kpi.iconColor"
        :loading="loading"
      />
    </div>

    <!-- Charts Row -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-12">
      <!-- Main Chart -->
      <div class="lg:col-span-2 bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-10">
        <div class="flex items-center justify-between mb-10">
          <div>
            <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-2">Réservations mensuelles</h3>
            <p class="text-sm text-[var(--neutral-500)] mt-1">Volume et tendances sur 12 mois</p>
          </div>
          <div class="flex items-center gap-1 bg-[var(--surface-base)] rounded-lg p-1.5 border border-[var(--border-default)]">
            <button
              v-for="period in ['7j', '30j', '12m']" :key="period"
              @click="selectedPeriod = period"
              class="px-4 py-2 rounded-md text-[13px] font-medium transition-colors"
              :class="selectedPeriod === period ? 'bg-[var(--miwa-500)]/10 text-[var(--miwa-400)]' : 'text-[var(--neutral-500)] hover:text-[var(--neutral-200)]'"
            >{{ period }}</button>
          </div>
        </div>
        <div class="h-[300px] relative">
          <canvas ref="chartCanvas" class="w-full h-full" />
        </div>
      </div>

      <!-- Satisfaction Score -->
      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-10 flex flex-col">
        <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-2">Satisfaction client</h3>
        <p class="text-sm text-[var(--neutral-500)] mt-1 mb-10">Score NPS moyen</p>

        <div class="flex-1 flex flex-col items-center justify-center">
          <div class="relative w-44 h-44">
            <svg viewBox="0 0 100 100" class="w-full h-full -rotate-90">
              <circle cx="50" cy="50" r="42" fill="transparent" stroke="rgba(255,255,255,0.04)" stroke-width="6" />
              <circle cx="50" cy="50" r="42" fill="transparent" stroke="var(--success)" stroke-width="6"
                stroke-dasharray="263.9" :stroke-dashoffset="263.9 * (1 - satisfaction / 100)" stroke-linecap="round"
                class="transition-all duration-1000" style="filter: drop-shadow(0 0 6px rgba(16,185,129,0.4))" />
            </svg>
            <div class="absolute inset-0 flex flex-col items-center justify-center">
              <span class="text-4xl font-bold text-white">{{ satisfaction }}</span>
              <span class="text-[11px] font-medium text-[var(--success)] uppercase tracking-wider mt-2">Excellent</span>
            </div>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-5 mt-8">
          <div class="text-center p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
            <p class="text-[11px] text-[var(--neutral-500)] uppercase tracking-wider mb-2">Note</p>
            <p class="text-xl font-semibold text-white">4.8/5</p>
          </div>
          <div class="text-center p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
            <p class="text-[11px] text-[var(--neutral-500)] uppercase tracking-wider mb-2">Avis</p>
            <p class="text-xl font-semibold text-white">1,247</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Bottom Row -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-12">
      <!-- Recent Table -->
      <div class="lg:col-span-2 bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
        <div class="px-8 py-6 border-b border-[var(--border-default)] flex items-center justify-between">
          <div>
            <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-1">Itinéraires récents</h3>
            <p class="text-sm text-[var(--neutral-500)] mt-1">Derniers voyages générés par l'IA</p>
          </div>
          <BaseButton variant="ghost" size="sm" @click="$router.push('/admin/itineraries')">Voir tout</BaseButton>
        </div>

        <!-- Loading -->
        <div v-if="loading" class="p-8 flex flex-col gap-5">
          <div v-for="n in 4" :key="n" class="flex items-center gap-5">
            <div class="skeleton w-10 h-10 rounded-lg" />
            <div class="flex-1 flex flex-col gap-2">
              <div class="skeleton h-3 w-32 rounded" />
              <div class="skeleton h-3 w-20 rounded" />
            </div>
          </div>
        </div>

        <!-- Data -->
        <table v-else class="w-full">
          <thead>
            <tr class="border-b border-[var(--border-default)]">
              <th class="px-8 py-4 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Utilisateur</th>
              <th class="px-8 py-4 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Destination</th>
              <th class="px-8 py-4 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Durée</th>
              <th class="px-8 py-4 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Statut</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[var(--border-default)]">
            <tr v-for="item in recentTrips" :key="item.id" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors">
              <td class="px-8 py-5">
                <div class="flex items-center gap-4">
                  <BaseAvatar :name="item.user" size="sm" />
                  <span class="text-sm text-[var(--neutral-200)]">{{ item.user }}</span>
                </div>
              </td>
              <td class="px-8 py-5 text-sm text-[var(--neutral-200)]">{{ item.dest }}</td>
              <td class="px-8 py-5 text-sm text-[var(--neutral-500)]">{{ item.days }} jours</td>
              <td class="px-8 py-5">
                <BaseBadge :variant="item.status === 'Validé' ? 'success' : 'info'" :dot="true">
                  {{ item.status }}
                </BaseBadge>
              </td>
            </tr>
          </tbody>
        </table>

        <!-- Empty State -->
        <BaseEmptyState v-if="!loading && recentTrips.length === 0" title="Aucun itinéraire" description="Aucun itinéraire récent à afficher." />
      </div>

      <!-- Quick Actions + AI Insight -->
      <div class="flex flex-col gap-8">
        <!-- Quick Actions -->
        <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
          <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-6">Actions rapides</h3>
          <div class="flex flex-col gap-4">
            <button
              v-for="action in quickActions" :key="action.label"
              @click="action.action"
              class="w-full flex items-center gap-5 p-5 rounded-lg bg-[rgba(255,255,255,0.02)] hover:bg-[rgba(255,255,255,0.05)] border border-[var(--border-default)] hover:border-[var(--border-hover)] transition-all group"
            >
              <div class="w-11 h-11 rounded-lg bg-[var(--miwa-500)]/10 flex items-center justify-center group-hover:bg-[var(--miwa-500)]/15 transition-colors">
                <component :is="action.icon" :size="18" class="text-[var(--miwa-500)]" />
              </div>
              <div class="text-left flex-1">
                <p class="text-sm font-medium text-[var(--neutral-200)] mb-1">{{ action.label }}</p>
                <p class="text-[12px] text-[var(--neutral-500)]">{{ action.description }}</p>
              </div>
              <ChevronRight :size="16" class="text-[var(--neutral-600)] group-hover:text-[var(--neutral-400)] group-hover:translate-x-0.5 transition-all" />
            </button>
          </div>
        </div>

        <!-- AI Insight Card -->
        <div class="bg-gradient-to-br from-[var(--miwa-500)]/5 to-[var(--accent-500)]/5 rounded-lg border border-[var(--miwa-500)]/15 p-8">
          <div class="flex items-center gap-3 mb-4">
            <Sparkles :size="16" class="text-[var(--miwa-400)]" />
            <span class="text-[11px] font-medium text-[var(--miwa-400)] uppercase tracking-wider">Insight IA</span>
          </div>
          <p class="text-sm text-[var(--neutral-200)] leading-relaxed mb-5">
            Les itinéraires de 5 jours vers Ouidah ont un taux de complétion 34% supérieur à la moyenne. Envisagez de mettre en avant cette durée.
          </p>
          <button class="text-[13px] font-medium text-[var(--miwa-400)] hover:text-[var(--miwa-300)] transition-colors inline-flex items-center gap-1">
            Explorer <ChevronRight :size="14" />
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
import {
  RefreshCw, Download, Users, Sparkles, CreditCard, CheckCircle,
  ChevronRight, Plus, FileText, Mail
} from 'lucide-vue-next';
import { api } from '../../services/api';
import AdminKpiCard from '../../components/admin/AdminKpiCard.vue';
import BaseButton from '../../components/ui/BaseButton.vue';
import BaseAvatar from '../../components/ui/BaseAvatar.vue';
import BaseBadge from '../../components/ui/BaseBadge.vue';
import BaseEmptyState from '../../components/ui/BaseEmptyState.vue';

const router = useRouter();
const loading = ref(true);
const refreshing = ref(false);
const selectedPeriod = ref('30j');
const lastUpdate = ref('--:--');
const satisfaction = ref(0);
const chartCanvas = ref(null);

const kpis = ref([
  { id: 1, title: 'Utilisateurs actifs', value: '—', change: '', trend: 'up', icon: Users, iconBg: 'bg-[var(--miwa-500)]/10', iconColor: 'text-[var(--miwa-500)]' },
  { id: 2, title: 'Itinéraires générés', value: '—', change: '', trend: 'up', icon: Sparkles, iconBg: 'bg-[var(--accent-500)]/10', iconColor: 'text-[var(--accent-500)]' },
  { id: 3, title: 'Revenus mensuels', value: '—', change: '', trend: 'up', icon: CreditCard, iconBg: 'bg-[var(--warning)]/10', iconColor: 'text-[var(--warning)]' },
  { id: 4, title: 'Taux conversion', value: '—', change: '', trend: 'up', icon: CheckCircle, iconBg: 'bg-[var(--success)]/10', iconColor: 'text-[var(--success)]' },
]);

const recentTrips = ref([]);

const quickActions = [
  { label: 'Nouvel itinéraire', description: 'Générer via IA', icon: Plus, action: () => router.push('/admin/itineraries') },
  { label: 'Rapport mensuel', description: 'Exporter en PDF', icon: FileText, action: () => {} },
  { label: 'Message équipe', description: 'Notifier les admins', icon: Mail, action: () => {} },
];

const fetchDashboard = async () => {
  try {
    const data = await api.get('/admin/dashboard-stats');
    if (data && data.kpis) {
      data.kpis.forEach((apiKpi, idx) => {
        if (kpis.value[idx]) {
          kpis.value[idx].value = String(apiKpi.value);
          kpis.value[idx].change = (apiKpi.trendUp ? '+' : '') + apiKpi.trend + '%';
          kpis.value[idx].trend = apiKpi.trendUp ? 'up' : 'down';
        }
      });
    }
    if (data && data.recentTrips) {
      recentTrips.value = data.recentTrips;
    }
    satisfaction.value = 86;
    lastUpdate.value = new Date().toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
  } catch (err) {
    console.error('Dashboard fetch error:', err);
    kpis.value[0].value = '2,847'; kpis.value[0].change = '+12%';
    kpis.value[1].value = '1,429'; kpis.value[1].change = '+8%';
    kpis.value[2].value = '€84,230'; kpis.value[2].change = '+23%';
    kpis.value[3].value = '24.8%'; kpis.value[3].change = '+2%';
    satisfaction.value = 86;
    recentTrips.value = [
      { id: 1, user: 'Marie Dupont', dest: 'Cotonou', days: 7, status: 'Validé' },
      { id: 2, user: 'Jean Martin', dest: 'Ouidah', days: 5, status: 'En attente' },
      { id: 3, user: 'Sophie Leroy', dest: 'Porto-Novo', days: 4, status: 'Validé' },
      { id: 4, user: 'Pierre Durand', dest: 'Grand-Popo', days: 3, status: 'En attente' },
    ];
    lastUpdate.value = new Date().toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
  } finally {
    loading.value = false;
  }
};

const refreshData = async () => {
  refreshing.value = true;
  await fetchDashboard();
  setTimeout(() => { refreshing.value = false; }, 600);
};

const exportReport = () => {};

const drawChart = () => {
  const canvas = chartCanvas.value;
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width * dpr;
  canvas.height = rect.height * dpr;
  ctx.scale(dpr, dpr);
  const data = [45, 52, 48, 65, 72, 68, 85, 92, 88, 95, 102, 110];
  const max = Math.max(...data) * 1.2;
  const w = rect.width, h = rect.height, pad = 40;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = 'rgba(255,255,255,0.03)'; ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) { const y = pad + (h - 2 * pad) * i / 4; ctx.beginPath(); ctx.moveTo(pad, y); ctx.lineTo(w - pad, y); ctx.stroke(); }
  ctx.beginPath(); ctx.strokeStyle = '#2D9CDB'; ctx.lineWidth = 2.5; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  data.forEach((v, i) => { const x = pad + (w - 2 * pad) * i / (data.length - 1); const y = h - pad - (v / max) * (h - 2 * pad); i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); });
  ctx.stroke();
  ctx.beginPath(); ctx.moveTo(pad, h - pad);
  data.forEach((v, i) => { const x = pad + (w - 2 * pad) * i / (data.length - 1); const y = h - pad - (v / max) * (h - 2 * pad); ctx.lineTo(x, y); });
  ctx.lineTo(w - pad, h - pad); ctx.closePath();
  const grad = ctx.createLinearGradient(0, pad, 0, h - pad); grad.addColorStop(0, 'rgba(45,156,219,0.15)'); grad.addColorStop(1, 'rgba(45,156,219,0)'); ctx.fillStyle = grad; ctx.fill();
  data.forEach((v, i) => { const x = pad + (w - 2 * pad) * i / (data.length - 1); const y = h - pad - (v / max) * (h - 2 * pad); ctx.beginPath(); ctx.fillStyle = '#0A0F1A'; ctx.arc(x, y, 5, 0, Math.PI * 2); ctx.fill(); ctx.beginPath(); ctx.fillStyle = '#2D9CDB'; ctx.arc(x, y, 3, 0, Math.PI * 2); ctx.fill(); });
  ctx.fillStyle = '#64748B'; ctx.font = '11px Inter, sans-serif'; ctx.textAlign = 'center';
  ['Mai', 'Juin', 'Juil', 'Août', 'Sep', 'Oct', 'Nov', 'Déc', 'Jan', 'Fév', 'Mar', 'Avr'].forEach((m, i) => { if (i % 2 === 0) { ctx.fillText(m, pad + (w - 2 * pad) * i / (data.length - 1), h - 12); } });
};

let resizeObs;
onMounted(async () => { await fetchDashboard(); drawChart(); resizeObs = new ResizeObserver(() => drawChart()); if (chartCanvas.value) resizeObs.observe(chartCanvas.value.parentElement); });
onUnmounted(() => { if (resizeObs) resizeObs.disconnect(); });
</script>
