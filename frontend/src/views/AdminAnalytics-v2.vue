<template>
  <div class="max-w-[1400px] mx-auto space-y-6">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-[24px] font-semibold text-[#E5E7EB]">Analytiques</h1>
        <p class="text-[14px] text-[#9CA3AF] mt-1">Insights détaillés sur l'activité de la plateforme</p>
      </div>
      
      <!-- Date Range Selector -->
      <div class="flex items-center gap-2 bg-[#0F172A] rounded-lg border border-[rgba(255,255,255,0.06)] p-1">
        <button 
          v-for="range in dateRanges" 
          :key="range.value"
          @click="selectedRange = range.value"
          class="px-3 py-1.5 rounded-md text-[13px] font-medium transition-colors"
          :class="selectedRange === range.value ? 'bg-[#2D9CDB]/10 text-[#2D9CDB]' : 'text-[#9CA3AF] hover:text-[#E5E7EB]'"
        >
          {{ range.label }}
        </button>
      </div>
    </div>

    <!-- Overview Stats -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div 
        v-for="stat in overviewStats" 
        :key="stat.label"
        class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6"
      >
        <p class="text-[13px] text-[#9CA3AF]">{{ stat.label }}</p>
        <p class="text-[32px] font-semibold text-[#E5E7EB] mt-2">{{ stat.value }}</p>
        <div class="mt-4 h-2 bg-white/[0.06] rounded-full overflow-hidden">
          <div 
            class="h-full rounded-full"
            :class="stat.color"
            :style="{ width: stat.percentage + '%' }"
          ></div>
        </div>
      </div>
    </div>

    <!-- Charts Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Revenue by Destination -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-6">Revenus par destination</h3>
        <div class="space-y-4">
          <div 
            v-for="(item, index) in revenueByDestination" 
            :key="item.destination"
            class="flex items-center gap-4"
          >
            <span class="text-[14px] text-[#9CA3AF] w-24">{{ item.destination }}</span>
            <div class="flex-1 h-8 bg-white/[0.03] rounded-lg overflow-hidden relative">
              <div 
                class="h-full rounded-lg transition-all duration-500"
                :class="index === 0 ? 'bg-[#2D9CDB]' : 'bg-[#2D9CDB]/' + (60 - index * 10)"
                :style="{ width: (item.amount / maxRevenue * 100) + '%' }"
              ></div>
              <span class="absolute right-3 top-1/2 -translate-y-1/2 text-[13px] font-medium text-[#E5E7EB]">
                €{{ item.amount.toLocaleString() }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <!-- User Activity Heatmap -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-2">Activité utilisateurs</h3>
        <p class="text-[13px] text-[#9CA3AF] mb-6">Connexions par jour de la semaine</p>
        
        <div class="grid grid-cols-7 gap-1">
          <div 
            v-for="day in activityData" 
            :key="day.day"
            class="flex flex-col items-center gap-2"
          >
            <div 
              class="w-full aspect-square rounded-md transition-colors"
              :class="getActivityColor(day.level)"
            ></div>
            <span class="text-[11px] text-[#64748B]">{{ day.day }}</span>
          </div>
        </div>
        
        <!-- Legend -->
        <div class="flex items-center gap-4 mt-6 text-[12px] text-[#9CA3AF]">
          <span>Faible</span>
          <div class="flex gap-1">
            <div class="w-4 h-4 rounded bg-white/[0.06]"></div>
            <div class="w-4 h-4 rounded bg-[#2D9CDB]/30"></div>
            <div class="w-4 h-4 rounded bg-[#2D9CDB]/50"></div>
            <div class="w-4 h-4 rounded bg-[#2D9CDB]/70"></div>
            <div class="w-4 h-4 rounded bg-[#2D9CDB]"></div>
          </div>
          <span>Élevé</span>
        </div>
      </div>
    </div>

    <!-- Conversion Funnel -->
    <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
      <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-6">Tunnel de conversion</h3>
      <div class="flex items-end justify-center gap-8 h-[200px]">
        <div 
          v-for="(step, index) in conversionFunnel" 
          :key="step.stage"
          class="flex flex-col items-center gap-3"
        >
          <div class="text-[14px] font-medium text-[#E5E7EB]">{{ step.count.toLocaleString() }}</div>
          <div 
            class="w-24 rounded-t-lg transition-all duration-500 relative group"
            :class="index === 0 ? 'bg-[#2D9CDB]' : 'bg-[#2D9CDB] opacity-' + (90 - index * 20)"
            :style="{ height: (step.count / conversionFunnel[0].count * 180) + 'px' }"
          >
            <!-- Tooltip -->
            <div class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 px-3 py-1.5 bg-[#1F2937] rounded-lg text-[12px] text-white whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity border border-[rgba(255,255,255,0.06)]">
              {{ step.percentage }}%
            </div>
          </div>
          <div class="text-center">
            <div class="text-[13px] font-medium text-[#E5E7EB]">{{ step.stage }}</div>
            <div class="text-[12px] text-[#64748B]">{{ step.percentage }}%</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Top Performers Table -->
    <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] overflow-hidden">
      <div class="px-6 py-4 border-b border-[rgba(255,255,255,0.06)]">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB]">Top expériences</h3>
      </div>
      <table class="w-full">
        <thead>
          <tr class="border-b border-[rgba(255,255,255,0.06)]">
            <th class="px-6 py-3 text-left text-[12px] font-medium text-[#9CA3AF] uppercase">Rang</th>
            <th class="px-6 py-3 text-left text-[12px] font-medium text-[#9CA3AF] uppercase">Expérience</th>
            <th class="px-6 py-3 text-left text-[12px] font-medium text-[#9CA3AF] uppercase">Réservations</th>
            <th class="px-6 py-3 text-left text-[12px] font-medium text-[#9CA3AF] uppercase">Revenus</th>
            <th class="px-6 py-3 text-left text-[12px] font-medium text-[#9CA3AF] uppercase">Note</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-[rgba(255,255,255,0.06)]">
          <tr 
            v-for="(item, index) in topExperiences" 
            :key="item.name"
            class="hover:bg-white/[0.02] transition-colors"
          >
            <td class="px-6 py-4">
              <span 
                class="w-6 h-6 rounded-full flex items-center justify-center text-[12px] font-medium"
                :class="index < 3 ? 'bg-[#2D9CDB]/20 text-[#2D9CDB]' : 'text-[#9CA3AF]'"
              >
                {{ index + 1 }}
              </span>
            </td>
            <td class="px-6 py-4 text-[14px] text-[#E5E7EB]">{{ item.name }}</td>
            <td class="px-6 py-4 text-[14px] text-[#9CA3AF]">{{ item.bookings }}</td>
            <td class="px-6 py-4 text-[14px] text-[#E5E7EB]">€{{ item.revenue.toLocaleString() }}</td>
            <td class="px-6 py-4">
              <div class="flex items-center gap-1">
                <Star :size="14" class="text-[#F59E0B] fill-[#F59E0B]" />
                <span class="text-[14px] text-[#E5E7EB]">{{ item.rating }}</span>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { Star } from 'lucide-vue-next';

const selectedRange = ref('30d');
const dateRanges = [
  { label: '7 jours', value: '7d' },
  { label: '30 jours', value: '30d' },
  { label: '90 jours', value: '90d' },
];

const overviewStats = ref([
  { label: 'Sessions totales', value: '12,847', percentage: 78, color: 'bg-[#2D9CDB]' },
  { label: 'Taux d\'engagement', value: '64.2%', percentage: 64, color: 'bg-[#10B981]' },
  { label: 'Pages vues', value: '45,231', percentage: 85, color: 'bg-[#2D9CDB]' },
]);

const revenueByDestination = ref([
  { destination: 'Cotonou', amount: 42500 },
  { destination: 'Ouidah', amount: 31800 },
  { destination: 'Porto-Novo', amount: 28400 },
  { destination: 'Abomey', amount: 19200 },
  { destination: 'Grand-Popo', amount: 15600 },
]);

const maxRevenue = computed(() => Math.max(...revenueByDestination.value.map(d => d.amount)));

const activityData = ref([
  { day: 'Lun', level: 2 },
  { day: 'Mar', level: 3 },
  { day: 'Mer', level: 4 },
  { day: 'Jeu', level: 3 },
  { day: 'Ven', level: 5 },
  { day: 'Sam', level: 4 },
  { day: 'Dim', level: 2 },
]);

const getActivityColor = (level) => {
  const colors = {
    1: 'bg-white/[0.06]',
    2: 'bg-[#2D9CDB]/30',
    3: 'bg-[#2D9CDB]/50',
    4: 'bg-[#2D9CDB]/70',
    5: 'bg-[#2D9CDB]',
  };
  return colors[level] || colors[1];
};

const conversionFunnel = ref([
  { stage: 'Visiteurs', count: 8540, percentage: 100 },
  { stage: 'Inscrits', count: 2840, percentage: 33 },
  { stage: 'Actifs', count: 1420, percentage: 17 },
  { stage: 'Payants', count: 568, percentage: 7 },
]);

const topExperiences = ref([
  { name: 'Visite Pythons de Ouidah', bookings: 342, revenue: 13680, rating: 4.9 },
  { name: 'Marché Dantokpa', bookings: 298, revenue: 5960, rating: 4.7 },
  { name: 'Palais Royaux Abomey', bookings: 267, revenue: 13350, rating: 4.8 },
  { name: 'Plage de Fidjrosse', bookings: 245, revenue: 7350, rating: 4.6 },
  { name: 'Village Ganvié', bookings: 198, revenue: 9900, rating: 4.5 },
]);
</script>
