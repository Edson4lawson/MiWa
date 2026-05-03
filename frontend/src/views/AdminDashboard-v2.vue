<template>
  <div class="max-w-[1400px] mx-auto space-y-8">
    <!-- Page Header -->
    <div class="flex items-center justify-between pb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[#E5E7EB]">Vue d'ensemble</h1>
        <p class="text-[15px] text-[#9CA3AF] mt-2">Performance système et métriques clés</p>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-[14px] text-[#9CA3AF]">Dernière mise à jour: {{ lastUpdate }}</span>
        <button
          @click="refreshData"
          class="p-2.5 rounded-lg bg-[#2D9CDB]/10 text-[#2D9CDB] hover:bg-[#2D9CDB]/20 transition-colors"
          :class="{ 'animate-spin': loading }"
        >
          <RefreshCw :size="18" />
        </button>
      </div>
    </div>

    <!-- KPI Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      <KpiCard
        v-for="kpi in kpis"
        :key="kpi.id"
        :title="kpi.title"
        :value="kpi.value"
        :change="kpi.change"
        :trend="kpi.trend"
        :icon="kpi.icon"
      />
    </div>

    <!-- Charts Row -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- Main Chart -->
      <div class="lg:col-span-2 bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <div class="flex items-center justify-between mb-8">
          <div>
            <h3 class="text-[18px] font-semibold text-[#E5E7EB]">Réservations mensuelles</h3>
            <p class="text-[14px] text-[#9CA3AF] mt-2">Volume et tendances sur 12 mois</p>
          </div>
          <div class="flex items-center gap-3">
            <button
              v-for="period in ['7j', '30j', '12m']"
              :key="period"
              @click="selectedPeriod = period"
              class="px-4 py-2 rounded-lg text-[13px] font-medium transition-colors"
              :class="selectedPeriod === period ? 'bg-[#2D9CDB]/10 text-[#2D9CDB]' : 'text-[#9CA3AF] hover:bg-white/5'"
            >
              {{ period }}
            </button>
          </div>
        </div>
        
        <!-- Chart Container -->
        <div class="h-[320px] relative">
          <canvas ref="chartCanvas" class="w-full h-full"></canvas>
        </div>
      </div>

      <!-- Satisfaction Score -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <h3 class="text-[18px] font-semibold text-[#E5E7EB] mb-3">Satisfaction client</h3>
        <p class="text-[14px] text-[#9CA3AF] mb-8">Score NPS moyen</p>
        
        <div class="flex flex-col items-center">
          <!-- Gauge Chart -->
          <div class="relative w-44 h-44">
            <svg viewBox="0 0 100 50" class="w-full h-full">
              <!-- Background arc -->
              <path
                d="M 10 50 A 40 40 0 0 1 90 50"
                fill="none"
                stroke="rgba(255,255,255,0.06)"
                stroke-width="8"
                stroke-linecap="round"
              />
              <!-- Value arc -->
              <path
                d="M 10 50 A 40 40 0 0 1 82 30"
                fill="none"
                stroke="#10B981"
                stroke-width="8"
                stroke-linecap="round"
              />
            </svg>
            <div class="absolute inset-0 flex flex-col items-center justify-center pt-8">
              <span class="text-[32px] font-bold text-white">{{ satisfactionScore }}</span>
              <span class="text-[12px] text-[#10B981] font-medium">Excellent</span>
            </div>
          </div>
          
          <!-- Stats -->
          <div class="w-full grid grid-cols-2 gap-5 mt-8">
            <div class="text-center p-4 rounded-xl bg-white/[0.02]">
              <p class="text-[12px] text-[#9CA3AF] uppercase tracking-wider">Note moyenne</p>
              <p class="text-[22px] font-semibold text-white mt-2">4.8/5</p>
            </div>
            <div class="text-center p-4 rounded-xl bg-white/[0.02]">
              <p class="text-[12px] text-[#9CA3AF] uppercase tracking-wider">Total avis</p>
              <p class="text-[22px] font-semibold text-white mt-2">1,247</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Bottom Row: Table + Quick Actions -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- Recent Itineraries Table -->
      <div class="lg:col-span-2 bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] overflow-hidden">
        <div class="px-8 py-6 border-b border-[rgba(255,255,255,0.06)] flex items-center justify-between">
          <div>
            <h3 class="text-[18px] font-semibold text-[#E5E7EB]">Itinéraires récents</h3>
            <p class="text-[14px] text-[#9CA3AF] mt-2">Derniers voyages générés par l'IA</p>
          </div>
          <button class="text-[14px] text-[#2D9CDB] hover:text-[#2D9CDB]/80 font-medium px-3 py-1.5 rounded-lg hover:bg-[#2D9CDB]/5 transition-colors">
            Voir tout
          </button>
        </div>
        
        <table class="w-full">
          <thead>
            <tr class="border-b border-[rgba(255,255,255,0.06)]">
              <th class="px-8 py-4 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Utilisateur</th>
              <th class="px-8 py-4 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Destination</th>
              <th class="px-8 py-4 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Durée</th>
              <th class="px-8 py-4 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Statut</th>
              <th class="px-8 py-4 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Date</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[rgba(255,255,255,0.06)]">
            <tr
              v-for="item in recentItineraries"
              :key="item.id"
              class="hover:bg-white/[0.02] transition-colors"
            >
              <td class="px-8 py-5">
                <div class="flex items-center gap-4">
                  <div class="w-10 h-10 rounded-xl bg-[#2D9CDB]/10 flex items-center justify-center">
                    <span class="text-[14px] font-semibold text-[#2D9CDB]">{{ item.user.charAt(0) }}</span>
                  </div>
                  <span class="text-[15px] text-[#E5E7EB]">{{ item.user }}</span>
                </div>
              </td>
              <td class="px-8 py-5 text-[15px] text-[#E5E7EB]">{{ item.destination }}</td>
              <td class="px-8 py-5 text-[15px] text-[#9CA3AF]">{{ item.duration }} jours</td>
              <td class="px-8 py-5">
                <span
                  class="inline-flex px-3 py-1.5 rounded-full text-[13px] font-medium"
                  :class="getStatusClass(item.status)"
                >
                  {{ item.status }}
                </span>
              </td>
              <td class="px-8 py-5 text-[15px] text-[#9CA3AF]">{{ item.date }}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Quick Actions -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <h3 class="text-[18px] font-semibold text-[#E5E7EB] mb-6">Actions rapides</h3>

        <div class="space-y-4">
          <button
            v-for="action in quickActions"
            :key="action.label"
            class="w-full flex items-center gap-4 p-5 rounded-lg bg-white/[0.02] hover:bg-white/5 border border-[rgba(255,255,255,0.06)] hover:border-[rgba(255,255,255,0.1)] transition-all group"
          >
            <div class="w-12 h-12 rounded-xl bg-[#2D9CDB]/10 flex items-center justify-center group-hover:bg-[#2D9CDB]/20 transition-colors">
              <component :is="action.icon" :size="20" class="text-[#2D9CDB]" />
            </div>
            <div class="text-left flex-1">
              <p class="text-[15px] font-medium text-[#E5E7EB]">{{ action.label }}</p>
              <p class="text-[13px] text-[#9CA3AF] mt-1">{{ action.description }}</p>
            </div>
            <ChevronRight :size="18" class="text-[#64748B] group-hover:text-[#E5E7EB] transition-colors" />
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { 
  RefreshCw, Users, Sparkles, CreditCard, CheckCircle,
  ChevronRight, FileText, Plus, Mail
} from 'lucide-vue-next';
import KpiCard from '../components/admin/KpiCard-v2.vue';

const loading = ref(false);
const lastUpdate = ref('14:32');
const selectedPeriod = ref('30j');
const satisfactionScore = ref(86);
const chartCanvas = ref(null);

const kpis = ref([
  { id: 1, title: 'Utilisateurs actifs', value: '2,847', change: '+12%', trend: 'up', icon: Users },
  { id: 2, title: 'Itinéraires générés', value: '1,429', change: '+8%', trend: 'up', icon: Sparkles },
  { id: 3, title: 'Revenus mensuels', value: '€84,230', change: '+23%', trend: 'up', icon: CreditCard },
  { id: 4, title: 'Taux conversion', value: '24.8%', change: '+2%', trend: 'up', icon: CheckCircle },
]);

const recentItineraries = ref([
  { id: 1, user: 'Marie Dupont', destination: 'Cotonou', duration: 7, status: 'Confirmé', date: '30 Avr' },
  { id: 2, user: 'Jean Martin', destination: 'Ouidah', duration: 5, status: 'En cours', date: '29 Avr' },
  { id: 3, user: 'Sophie Leroy', destination: 'Porto-Novo', duration: 4, status: 'Confirmé', date: '28 Avr' },
  { id: 4, user: 'Pierre Durand', destination: 'Grand-Popo', duration: 3, status: 'Planifié', date: '27 Avr' },
  { id: 5, user: 'Claire Bernard', destination: 'Abomey', duration: 6, status: 'Confirmé', date: '26 Avr' },
]);

const quickActions = [
  { label: 'Nouvel itinéraire', description: 'Générer via IA', icon: Plus },
  { label: 'Rapport mensuel', description: 'Exporter PDF', icon: FileText },
  { label: 'Message équipe', description: 'Notifier admin', icon: Mail },
];

const getStatusClass = (status) => {
  const classes = {
    'Confirmé': 'bg-[#10B981]/10 text-[#10B981]',
    'En cours': 'bg-[#2D9CDB]/10 text-[#2D9CDB]',
    'Planifié': 'bg-[#F59E0B]/10 text-[#F59E0B]',
  };
  return classes[status] || 'bg-white/10 text-white';
};

const refreshData = () => {
  loading.value = true;
  setTimeout(() => {
    loading.value = false;
    lastUpdate.value = new Date().toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
  }, 1000);
};

// Simple canvas chart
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
  const width = rect.width;
  const height = rect.height;
  const padding = 40;
  
  // Clear
  ctx.clearRect(0, 0, width, height);
  
  // Draw grid lines
  ctx.strokeStyle = 'rgba(255, 255, 255, 0.03)';
  ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const y = padding + (height - 2 * padding) * i / 4;
    ctx.beginPath();
    ctx.moveTo(padding, y);
    ctx.lineTo(width - padding, y);
    ctx.stroke();
  }
  
  // Draw line
  ctx.beginPath();
  ctx.strokeStyle = '#2D9CDB';
  ctx.lineWidth = 3;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  
  data.forEach((value, i) => {
    const x = padding + (width - 2 * padding) * i / (data.length - 1);
    const y = height - padding - (value / max) * (height - 2 * padding);
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  });
  ctx.stroke();
  
  // Draw gradient fill
  ctx.beginPath();
  ctx.moveTo(padding, height - padding);
  data.forEach((value, i) => {
    const x = padding + (width - 2 * padding) * i / (data.length - 1);
    const y = height - padding - (value / max) * (height - 2 * padding);
    ctx.lineTo(x, y);
  });
  ctx.lineTo(width - padding, height - padding);
  ctx.closePath();
  
  const gradient = ctx.createLinearGradient(0, padding, 0, height - padding);
  gradient.addColorStop(0, 'rgba(45, 156, 219, 0.2)');
  gradient.addColorStop(1, 'rgba(45, 156, 219, 0)');
  ctx.fillStyle = gradient;
  ctx.fill();
  
  // Draw points
  data.forEach((value, i) => {
    const x = padding + (width - 2 * padding) * i / (data.length - 1);
    const y = height - padding - (value / max) * (height - 2 * padding);
    
    ctx.beginPath();
    ctx.fillStyle = '#0B1220';
    ctx.arc(x, y, 6, 0, Math.PI * 2);
    ctx.fill();
    
    ctx.beginPath();
    ctx.fillStyle = '#2D9CDB';
    ctx.arc(x, y, 4, 0, Math.PI * 2);
    ctx.fill();
  });
  
  // X labels
  ctx.fillStyle = '#64748B';
  ctx.font = '11px sans-serif';
  ctx.textAlign = 'center';
  const months = ['Mai', 'Juin', 'Juil', 'Août', 'Sep', 'Oct', 'Nov', 'Déc', 'Jan', 'Fév', 'Mar', 'Avr'];
  months.forEach((month, i) => {
    if (i % 2 === 0) {
      const x = padding + (width - 2 * padding) * i / (data.length - 1);
      ctx.fillText(month, x, height - 15);
    }
  });
};

let resizeObserver;

onMounted(() => {
  drawChart();
  resizeObserver = new ResizeObserver(() => {
    drawChart();
  });
  if (chartCanvas.value) {
    resizeObserver.observe(chartCanvas.value.parentElement);
  }
});

onUnmounted(() => {
  if (resizeObserver) resizeObserver.disconnect();
});
</script>
