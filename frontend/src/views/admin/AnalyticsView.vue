<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <div class="flex items-center justify-between mb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Analytiques</h1>
        <p class="text-[15px] text-[var(--neutral-500)] mt-2">Insights détaillés sur l'activité</p>
      </div>
      <div class="flex items-center gap-1 bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-1.5">
        <button v-for="r in ranges" :key="r.value" @click="range = r.value" class="px-4 py-2 rounded-md text-[13px] font-medium transition-colors" :class="range === r.value ? 'bg-[var(--miwa-500)]/10 text-[var(--miwa-400)]' : 'text-[var(--neutral-500)] hover:text-[var(--neutral-200)]'">{{ r.label }}</button>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
      <div v-for="s in overviewStats" :key="s.label" class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <p class="text-[13px] text-[var(--neutral-500)] mb-3">{{ s.label }}</p>
        <p class="text-3xl font-semibold text-[var(--neutral-200)] mb-5">{{ s.value }}</p>
        <div class="h-2 bg-[rgba(255,255,255,0.04)] rounded-full overflow-hidden">
          <div class="h-full rounded-full" :class="s.color" :style="{ width: s.pct + '%' }" />
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-10">
      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-8">Revenus par destination</h3>
        <div class="flex flex-col gap-5">
          <div v-for="d in revenueData" :key="d.dest" class="flex items-center gap-5">
            <span class="text-sm text-[var(--neutral-400)] w-28">{{ d.dest }}</span>
            <div class="flex-1 h-10 bg-[rgba(255,255,255,0.03)] rounded-lg overflow-hidden relative">
              <div class="h-full rounded-lg bg-[var(--miwa-500)]" :style="{ width: (d.amount / 42500 * 100) + '%', opacity: 0.4 + (d.amount / 42500 * 0.6) }" />
              <span class="absolute right-4 top-1/2 -translate-y-1/2 text-[13px] font-medium text-[var(--neutral-200)]">€{{ d.amount.toLocaleString() }}</span>
            </div>
          </div>
        </div>
      </div>

      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-8">Tunnel de conversion</h3>
        <div class="flex items-end justify-center gap-8 h-[220px]">
          <div v-for="step in funnel" :key="step.stage" class="flex flex-col items-center gap-3">
            <span class="text-sm font-medium text-[var(--neutral-200)]">{{ step.count.toLocaleString() }}</span>
            <div class="w-20 rounded-t-lg bg-[var(--miwa-500)] transition-all relative group" :style="{ height: (step.count / funnel[0].count * 180) + 'px', opacity: 0.4 + (step.count / funnel[0].count * 0.6) }">
              <div class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 px-2.5 py-1.5 bg-[var(--surface-overlay)] rounded text-[11px] text-white opacity-0 group-hover:opacity-100 transition-opacity border border-[var(--border-default)]">{{ step.pct }}%</div>
            </div>
            <span class="text-[12px] text-[var(--neutral-500)] mt-1">{{ step.stage }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
      <div class="px-10 py-8 border-b border-[var(--border-default)]">
        <h3 class="text-lg font-semibold text-[var(--neutral-200)]">Top expériences</h3>
      </div>
      <table class="w-full">
        <thead><tr class="border-b border-[var(--border-default)]">
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">#</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Expérience</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Réservations</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Revenus</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Note</th>
        </tr></thead>
        <tbody class="divide-y divide-[var(--border-default)]">
          <tr v-for="(exp, idx) in topExps" :key="exp.name" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors">
            <td class="px-10 py-6"><span class="w-7 h-7 rounded-full flex items-center justify-center text-[12px] font-medium" :class="idx < 3 ? 'bg-[var(--miwa-500)]/15 text-[var(--miwa-400)]' : 'text-[var(--neutral-500)]'">{{ idx + 1 }}</span></td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-200)]">{{ exp.name }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)]">{{ exp.bookings }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-200)]">€{{ exp.revenue.toLocaleString() }}</td>
            <td class="px-10 py-6"><div class="flex items-center gap-1.5"><Star :size="14" class="text-[var(--warning)] fill-[var(--warning)]" /><span class="text-sm text-[var(--neutral-200)]">{{ exp.rating }}</span></div></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { Star } from 'lucide-vue-next';

const range = ref('30d');
const ranges = [{ label: '7 jours', value: '7d' }, { label: '30 jours', value: '30d' }, { label: '90 jours', value: '90d' }];
const overviewStats = [
  { label: 'Sessions totales', value: '12,847', pct: 78, color: 'bg-[var(--miwa-500)]' },
  { label: "Taux d'engagement", value: '64.2%', pct: 64, color: 'bg-[var(--success)]' },
  { label: 'Pages vues', value: '45,231', pct: 85, color: 'bg-[var(--miwa-500)]' },
];
const revenueData = [
  { dest: 'Cotonou', amount: 42500 }, { dest: 'Ouidah', amount: 31800 }, { dest: 'Porto-Novo', amount: 28400 },
  { dest: 'Abomey', amount: 19200 }, { dest: 'Grand-Popo', amount: 15600 },
];
const funnel = [
  { stage: 'Visiteurs', count: 8540, pct: 100 }, { stage: 'Inscrits', count: 2840, pct: 33 },
  { stage: 'Actifs', count: 1420, pct: 17 }, { stage: 'Payants', count: 568, pct: 7 },
];
const topExps = [
  { name: 'Pythons de Ouidah', bookings: 342, revenue: 13680, rating: 4.9 },
  { name: 'Marché Dantokpa', bookings: 298, revenue: 5960, rating: 4.7 },
  { name: 'Palais Royaux Abomey', bookings: 267, revenue: 13350, rating: 4.8 },
  { name: 'Plage de Fidjrosse', bookings: 245, revenue: 7350, rating: 4.6 },
  { name: 'Village Ganvié', bookings: 198, revenue: 9900, rating: 4.5 },
];
</script>
