<template>
  <div class="analytics-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 font-plus-jakarta">
    <!-- Header V3 Elite -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div class="header-text-cluster">
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Analytique MIWA</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Analysez les tendances de croissance et de conversion pour le Q2 2024.</p>
      </div>
      <div class="flex gap-4">
        <button class="px-8 py-4 bg-miwa-rivera text-white rounded-2xl font-black text-[12px] uppercase tracking-widest shadow-xl shadow-miwa-rivera/20 hover:scale-[1.03] transition-all flex items-center gap-4 group">
          <Download :size="18" class="group-hover:rotate-12 transition-transform" /> Exporter PDF
        </button>
      </div>
    </div>

    <!-- Analytics Dashboard Matrix -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-10 mb-20">
      
      <!-- Primary Data: Growth Chart -->
      <div class="xl:col-span-8">
        <div class="bg-white rounded-[40px] shadow-[0_30px_60px_rgba(0,0,0,0.02)] border border-slate-50 p-12 h-full group hover:shadow-2xl transition-all duration-700">
           <div class="flex items-center justify-between mb-12 pb-8 border-b border-slate-50">
              <h3 class="font-black text-2xl text-slate-900 tracking-tight">Expansion du Chiffre d'Affaires</h3>
              <div class="flex items-center gap-4 bg-miwa-emerald/5 px-6 py-2 rounded-xl border border-miwa-emerald/10">
                 <span class="text-[14px] font-black text-miwa-emerald animate-pulse">+18.4%</span>
              </div>
           </div>
           <div class="h-[480px]">
             <AdminActivityChart />
           </div>
        </div>
      </div>

      <!-- Conversion Intelligence -->
      <div class="xl:col-span-4">
        <div class="bg-slate-950 rounded-[40px] p-10 text-white h-full relative overflow-hidden group shadow-2xl transition-all duration-700">
           <div class="absolute -right-16 -top-16 opacity-10 group-hover:rotate-12 transition-all">
              <BarChart3 :size="240" stroke-width="1.5" />
           </div>
           <h3 class="font-black text-[10px] uppercase tracking-[0.3em] text-miwa-rivera mb-12 relative z-10">Entonnoir de Conversion</h3>
           <div class="space-y-12 relative z-10">
              <div v-for="step in funnel" :key="step.name" class="funnel-step group/step">
                 <div class="flex justify-between items-end mb-4">
                    <span class="text-[15px] font-black tracking-tight group-hover/step:text-miwa-rivera transition-all">{{ step.name }}</span>
                    <span class="text-3xl font-black text-miwa-rivera group-hover/step:scale-110 transition-transform origin-right">{{ step.count }}</span>
                 </div>
                 <div class="w-full h-1.5 bg-white/10 rounded-full overflow-hidden mb-2">
                    <div class="h-full bg-white opacity-90 transition-all duration-1000" :style="{ width: step.percentage + '%' }"></div>
                 </div>
                 <p class="text-[9px] font-extrabold text-white/30 uppercase tracking-[0.2em]">{{ step.percentage }}% de conversion effective</p>
              </div>
           </div>
           <button class="w-full mt-20 py-4 bg-white/5 border border-white/10 text-white rounded-2xl font-black text-[11px] uppercase tracking-widest hover:bg-white hover:text-slate-900 transition-all">Télécharger Rapport Détails</button>
        </div>
      </div>

    </div>

    <!-- Geo & Tech Heat Matrix -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-10">
       <div v-for="geo in ['Cotonou', 'Ouidah', 'Grand-Popo']" :key="geo" class="bg-white p-10 rounded-[32px] border border-slate-50 shadow-sm hover:shadow-2xl hover:translate-y-[-5px] transition-all flex items-center justify-between">
          <div>
             <h4 class="text-2xl font-black text-slate-900 tracking-tighter mb-1">{{ geo }}</h4>
             <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest">Région Principale</p>
          </div>
          <div class="text-right">
             <p class="text-[20px] font-black text-miwa-rivera">72%</p>
             <p class="text-[9px] font-black text-slate-400 uppercase tracking-widest">Expansion Brute</p>
          </div>
       </div>
    </div>
  </div>
</template>

<script setup>
import { BarChart3, Download } from 'lucide-vue-next';
import AdminActivityChart from '../components/admin/AdminActivityChart.vue';

const funnel = [
  { name: 'Visites MiWa', count: '14,2k', percentage: 100 },
  { name: 'Générations AI', count: '8,4k', percentage: 59 },
  { name: 'Paiements Confirmés', count: '1,2k', percentage: 14 }
];
</script>
