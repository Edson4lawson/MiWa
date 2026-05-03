<template>
  <div class="analytics-v4 animate-in fade-in duration-1000 font-plus-jakarta pb-10">
    
    <!-- Ultra-Premium Header -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-end gap-8 mb-12">
       <div>
          <div class="flex items-center gap-3 mb-3">
             <div class="w-2 h-2 bg-miwa-rivera rounded-full shadow-[0_0_10px_var(--miwa-rivera)] animate-pulse"></div>
             <span class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Intelligence Business</span>
          </div>
          <h1 class="text-4xl font-bold text-white tracking-tight mb-2 font-outfit">Analytique MIWA</h1>
          <p class="text-slate-400 font-medium text-[14px]">Expansion stratégique et métriques de conversion pour le cycle Q2.</p>
       </div>
       <div class="flex items-center gap-4">
          <button class="px-6 py-3 bg-miwa-rivera hover:bg-opacity-90 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 shadow-xl shadow-miwa-rivera/20">
             <Download :size="16" /> Exporter Rapport PDF
          </button>
       </div>
    </div>

    <!-- Data Matrix -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-8 mb-10">
       
       <!-- Main Revenue Flux -->
       <div class="xl:col-span-8">
          <div class="glass-premium p-10 rounded-[40px] group transition-all duration-700 h-full relative overflow-hidden">
             <div class="absolute inset-0 bg-gradient-to-tr from-miwa-rivera/5 to-transparent pointer-events-none"></div>
             <div class="flex items-center justify-between mb-12 pb-6 border-b border-white/5">
                <div>
                   <h3 class="font-bold text-2xl text-white font-outfit">Flux de Croissance</h3>
                   <p class="text-[12px] text-slate-500 mt-1">Évolution des revenus nets sur les 12 derniers jours</p>
                </div>
                <div class="flex items-center gap-4">
                   <div class="flex items-center gap-2 bg-miwa-emerald/10 px-4 py-2 rounded-xl border border-miwa-emerald/10">
                      <span class="text-[12px] font-black text-miwa-emerald">+18.4%</span>
                   </div>
                </div>
             </div>
             <div class="h-[400px]">
                <AdminActivityChart />
             </div>
          </div>
       </div>

       <!-- Conversion Funnel Section -->
       <div class="xl:col-span-4">
          <div class="glass-premium p-10 rounded-[40px] h-full relative overflow-hidden group">
             <div class="absolute -right-16 -top-16 opacity-5 scale-150 rotate-12 group-hover:rotate-0 transition-all duration-1000">
                <BarChart3 :size="250" stroke-width="1" class="text-miwa-rivera" />
             </div>
             
             <div class="relative z-10">
                <h3 class="font-black text-[11px] uppercase tracking-[0.3em] text-miwa-rivera mb-12 flex items-center gap-2">
                   <Zap :size="14" /> Entonnoir de Conversion
                </h3>
                
                <div class="space-y-12">
                   <div v-for="step in funnel" :key="step.name" class="group/step">
                      <div class="flex justify-between items-end mb-4">
                         <span class="text-[15px] font-bold text-slate-400 group-hover/step:text-white transition-all">{{ step.name }}</span>
                         <span class="text-3xl font-black text-white group-hover/step:scale-110 transition-transform origin-right">{{ step.count }}</span>
                      </div>
                      <div class="w-full h-1.5 bg-black/40 rounded-full overflow-hidden mb-3 border border-white/5">
                         <div class="h-full bg-gradient-to-r from-miwa-rivera to-miwa-emerald opacity-90 transition-all duration-1000 shadow-[0_0_10px_var(--miwa-rivera)]" :style="{ width: step.percentage + '%' }"></div>
                      </div>
                      <div class="flex justify-between">
                         <p class="text-[10px] font-black text-slate-600 uppercase tracking-widest">{{ step.percentage }}% DE RÉUSSITE</p>
                         <p class="text-[10px] font-black text-miwa-emerald">OPTIMAL</p>
                      </div>
                   </div>
                </div>
                
                <button class="w-full mt-16 py-4 bg-white/[0.03] border border-white/10 text-white rounded-2xl font-black text-[10px] uppercase tracking-[0.2em] hover:bg-white hover:text-slate-950 transition-all shadow-xl">Analyse Profonde</button>
             </div>
          </div>
       </div>

    </div>

    <!-- Geographical Heat Matrix -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
       <div v-for="geo in geos" :key="geo.name" class="glass-premium p-8 rounded-[32px] group hover:bg-white/5 transition-all flex items-center justify-between border-white/5">
          <div class="flex items-center gap-5">
             <div class="w-12 h-12 rounded-2xl bg-white/5 border border-white/10 flex items-center justify-center text-miwa-rivera group-hover:scale-110 transition-transform">
                <Map :size="20" />
             </div>
             <div>
                <h4 class="text-xl font-bold text-white tracking-tight font-outfit">{{ geo.name }}</h4>
                <p class="text-[10px] font-black text-slate-600 uppercase tracking-widest">Région Prioritaire</p>
             </div>
          </div>
          <div class="text-right">
             <p class="text-2xl font-black text-white tracking-tighter">{{ geo.growth }}%</p>
             <div class="flex items-center justify-end gap-1 text-[9px] font-black text-miwa-emerald uppercase tracking-widest">
                <TrendingUp :size="10" /> Croissance
             </div>
          </div>
       </div>
    </div>
  </div>
</template>

<script setup>
import { BarChart3, Download, Zap, Map, TrendingUp } from 'lucide-vue-next';
import AdminActivityChart from '../components/admin/AdminActivityChart.vue';

const funnel = [
  { name: 'Visites Uniques', count: '14.2k', percentage: 100 },
  { name: 'Intention de Voyage', count: '8.4k', percentage: 59 },
  { name: 'Réservations MiWa', count: '1.2k', percentage: 14 }
];

const geos = [
  { name: 'Cotonou', growth: 72 },
  { name: 'Ouidah', growth: 64 },
  { name: 'Grand-Popo', growth: 58 }
];
</script>

<style scoped>
.glass-premium {
  background: rgba(255, 255, 255, 0.03);
  backdrop-filter: blur(25px) saturate(150%);
  -webkit-backdrop-filter: blur(25px) saturate(150%);
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 10px 40px -10px rgba(0, 0, 0, 0.5);
}
.font-outfit { font-family: 'Outfit', sans-serif; }
</style>
