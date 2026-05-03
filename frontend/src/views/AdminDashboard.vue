<template>
  <div class="dashboard-v4 animate-in fade-in duration-1000 font-plus-jakarta pb-10">
    
    <!-- Ultra-Premium Header -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-end gap-8 mb-12">
       <div>
          <div class="flex items-center gap-3 mb-3">
             <div class="w-2 h-2 bg-miwa-rivera rounded-full animate-pulse shadow-[0_0_10px_var(--miwa-rivera)]"></div>
             <span class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Flux de Données Temps Réel</span>
          </div>
          <h1 class="text-4xl font-bold text-white tracking-tight mb-2 font-outfit">Performance Système</h1>
          <p class="text-slate-400 font-medium text-[14px]">Analytique stratégique et gestion opérationnelle de la plateforme MiWa.</p>
       </div>
       <div class="flex items-center gap-4">
          <div class="glass-premium px-4 py-2 flex items-center gap-4 rounded-xl border-white/5">
             <div class="flex flex-col items-end">
                <span class="text-[10px] font-black text-slate-500 uppercase tracking-widest">Dernière Sync</span>
                <span class="text-[12px] font-bold text-white">Il y a 2m</span>
             </div>
             <button class="w-8 h-8 rounded-lg bg-white/5 border border-white/10 flex items-center justify-center text-slate-400 hover:text-white transition-all">
                <RefreshCw :size="14" />
             </button>
          </div>
          <button class="px-6 py-3 bg-miwa-rivera hover:bg-opacity-90 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 shadow-xl shadow-miwa-rivera/20 group">
             <Download :size="16" class="group-hover:translate-y-1 transition-transform" /> 
             Rapport Trimestriel
          </button>
       </div>
    </div>

    <!-- KPI Matrix: Impeccable AI Design -->
    <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-10">
       <div v-for="(k, idx) in kpis" :key="k.label" class="glass-premium p-8 rounded-[32px] group hover:bg-white/5 transition-all duration-500 cursor-default relative overflow-hidden">
          <!-- Subtle Glow Overlay -->
          <div class="absolute -right-4 -top-4 w-24 h-24 bg-white/5 rounded-full blur-3xl group-hover:bg-white/10 transition-all"></div>
          
          <div class="flex items-center justify-between mb-8 relative z-10">
             <div class="w-12 h-12 rounded-2xl flex items-center justify-center bg-white/5 border border-white/10 group-hover:border-white/20 transition-all shadow-inner">
                <component :is="k.icon" :size="20" :class="k.colorClass" stroke-width="2" />
             </div>
             <div :class="k.trendUp ? 'text-miwa-emerald' : 'text-red-400'" class="flex items-center gap-1.5 text-[11px] font-black">
                <span v-if="k.trendUp">+</span>{{ k.trend }}%
                <TrendingUp v-if="k.trendUp" :size="14" />
                <TrendingDown v-else :size="14" />
             </div>
          </div>
          
          <div class="relative z-10">
             <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.2em] mb-2">{{ k.label }}</p>
             <h3 class="text-4xl font-bold text-white tracking-tighter">{{ k.value }}</h3>
             <div class="w-full h-1 bg-white/5 rounded-full mt-6 overflow-hidden">
                <div class="h-full bg-gradient-to-r transition-all duration-1000" 
                     :class="[idx === 0 ? 'from-indigo-500' : (idx === 1 ? 'from-miwa-rivera' : (idx === 2 ? 'from-miwa-emerald' : 'from-orange-400'))]"
                     :style="{ width: '65%' }"></div>
             </div>
          </div>
       </div>
    </div>

    <!-- Analytical Grid -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-8 mb-10">
       
       <!-- Main Volume Chart (Glass Container) -->
       <div class="xl:col-span-8 glass-premium p-8 rounded-[40px] group transition-all duration-700">
          <div class="flex justify-between items-center mb-12">
             <div>
                <h3 class="text-xl font-bold text-white font-outfit">Dynamique de Croissance</h3>
                <p class="text-[12px] text-slate-500 font-medium">Flux mensuel des réservations et itinéraires IA</p>
             </div>
             <div class="flex gap-2 bg-black/20 p-1.5 rounded-xl border border-white/5">
                <button class="px-4 py-1.5 rounded-lg text-[10px] font-black uppercase text-white bg-white/10">Volume</button>
                <button class="px-4 py-1.5 rounded-lg text-[10px] font-black uppercase text-slate-500 hover:text-white transition-all">Valeur</button>
             </div>
          </div>
          
          <div class="h-[350px] relative flex items-end justify-between gap-3 px-4">
             <div v-for="(val, i) in chartHeights" :key="i" class="flex-1 flex flex-col items-center justify-end group/bar">
                <div class="w-full max-w-[32px] rounded-2xl relative transition-all duration-700 overflow-hidden cursor-pointer"
                     :class="[val > 70 ? 'bg-miwa-rivera' : (val > 40 ? 'bg-miwa-emerald/80' : 'bg-slate-700/50')]"
                     :style="{ height: val + '%' }">
                   <div class="absolute inset-0 bg-gradient-to-t from-black/40 via-transparent to-white/10"></div>
                   
                   <!-- Tooltip Fake -->
                   <div class="absolute -top-10 left-1/2 -translate-x-1/2 bg-white text-slate-950 px-2 py-1 rounded text-[10px] font-black opacity-0 group-hover/bar:opacity-100 transition-opacity">
                      {{ val }}%
                   </div>
                </div>
                <span class="text-[9px] font-black text-slate-600 mt-4 uppercase group-hover/bar:text-white transition-colors">{{ ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Juin', 'Juil'][i] }}</span>
             </div>
          </div>
       </div>

       <!-- Secondary Pulse: Satisfaction Matrix -->
       <div class="xl:col-span-4 glass-premium p-8 rounded-[40px] flex flex-col relative overflow-hidden">
          <div class="absolute inset-0 bg-gradient-to-b from-miwa-emerald/5 to-transparent pointer-events-none"></div>
          
          <div class="mb-10">
             <h3 class="text-xl font-bold text-white font-outfit">Indice MiWa</h3>
             <p class="text-[12px] text-slate-500 font-medium">Score de satisfaction globale (Customer Effort Score)</p>
          </div>
          
          <div class="flex-1 flex flex-col items-center justify-center pt-4">
             <div class="relative w-56 h-56 flex items-center justify-center">
                <svg viewBox="0 0 100 100" class="w-full h-full rotate-[-90deg]">
                  <circle cx="50" cy="50" r="42" fill="transparent" stroke="rgba(255,255,255,0.03)" stroke-width="6" />
                  <circle cx="50" cy="50" r="42" fill="transparent" stroke="#10B981" stroke-width="6" 
                          stroke-dasharray="263.8" stroke-dashoffset="37" stroke-linecap="round" class="drop-shadow-[0_0_8px_rgba(16,185,129,0.5)]" />
                </svg>
                <div class="absolute flex flex-col items-center text-center">
                   <h4 class="text-5xl font-black text-white tracking-widest">86%</h4>
                   <p class="text-[10px] font-black text-miwa-emerald uppercase tracking-[0.3em] mt-2">Ultra Satisfait</p>
                </div>
             </div>
          </div>
          
          <div class="mt-10 grid grid-cols-2 gap-4">
             <div class="p-4 bg-white/5 rounded-2xl border border-white/5">
                <p class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-1">Moyenne</p>
                <p class="text-lg font-black text-white">4.82/5</p>
             </div>
             <div class="p-4 bg-white/5 rounded-2xl border border-white/5">
                <p class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-1">Total Avis</p>
                <p class="text-lg font-black text-white">1,248</p>
             </div>
          </div>
       </div>

    </div>

    <!-- Recent Intelligence Matrix -->
    <div class="glass-premium rounded-[32px] overflow-hidden group">
       <div class="px-8 py-6 border-b border-white/5 flex justify-between items-center bg-white/[0.02]">
          <div class="flex items-center gap-3">
             <div class="w-8 h-8 bg-miwa-rivera/10 rounded-lg flex items-center justify-center text-miwa-rivera">
                <Zap :size="16" />
             </div>
             <h3 class="text-lg font-bold text-white font-outfit uppercase tracking-tight">Activités Récentes</h3>
          </div>
          <button class="text-[11px] font-black text-slate-500 hover:text-miwa-rivera uppercase tracking-widest transition-all flex items-center gap-2 group-hover:translate-x-1 duration-300">
             Accéder au journal <ChevronRight :size="14" />
          </button>
       </div>
       <div class="overflow-x-auto w-full">
          <table class="w-full text-left">
             <thead>
                <tr class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em] border-b border-white/5">
                   <th class="py-5 px-8">Identité</th>
                   <th class="py-5 px-8">Destination Stratégique</th>
                   <th class="py-5 px-8">Chronologie</th>
                   <th class="py-5 px-8">Statut Opérationnel</th>
                </tr>
             </thead>
             <tbody class="divide-y divide-white/5">
                <tr v-for="it in recentData" :key="it.id" class="hover:bg-white/[0.04] transition-all cursor-pointer group/row">
                   <td class="py-6 px-8">
                      <div class="flex items-center gap-3">
                         <div class="w-10 h-10 rounded-xl bg-slate-800 border border-white/5 flex items-center justify-center text-[12px] font-black text-white group-hover/row:border-miwa-rivera/30 transition-all">
                            {{ it.user.charAt(0) }}
                         </div>
                         <div>
                            <div class="text-[14px] font-bold text-white leading-none mb-1">{{ it.user }}</div>
                            <div class="text-[10px] font-medium text-slate-500">ID: #{{ it.id }}</div>
                         </div>
                      </div>
                   </td>
                   <td class="py-6 px-8">
                      <div class="flex flex-col">
                        <span class="text-[14px] font-bold text-slate-200">{{ it.dest }}</span>
                        <span class="text-[10px] font-bold text-miwa-rivera uppercase tracking-widest">{{ it.days }} Jours / AI Optimized</span>
                      </div>
                   </td>
                   <td class="py-6 px-8">
                      <div class="text-[12px] font-bold text-slate-400">Aujourd'hui, 14:22</div>
                   </td>
                   <td class="py-6 px-8">
                      <span class="px-4 py-1.5 rounded-full text-[9px] font-black uppercase tracking-widest transition-all"
                         :class="it.status === 'Validé' ? 'bg-miwa-emerald/10 text-miwa-emerald border border-miwa-emerald/20' : 'bg-miwa-rivera/10 text-miwa-rivera border border-miwa-rivera/20'">
                         {{ it.status }}
                      </span>
                   </td>
                </tr>
             </tbody>
          </table>
       </div>
    </div>

  </div>
</template>

<script setup>
import { 
  Users, Sparkles, CreditCard, CheckCircle, 
  TrendingUp, TrendingDown, RefreshCw, Download, 
  Zap, ChevronRight 
} from 'lucide-vue-next';
import { ref, onMounted } from 'vue';
import { api } from '../services/api';

const kpis = ref([]);
const chartHeights = ref([65, 45, 80, 55, 90, 75, 85]); // Fallback mock
const recentData = ref([]);

onMounted(async () => {
  try {
     const data = await api.get('/admin/dashboard-stats');
     
     if (data) {
        kpis.value = data.kpis.map((kpi, idx) => ({
           ...kpi,
           icon: [Users, Sparkles, CreditCard, CheckCircle][idx] || Users,
           colorClass: ['text-indigo-400', 'text-miwa-rivera', 'text-miwa-emerald', 'text-orange-400'][idx] || 'text-white'
        }));
        
        if (data.chartHeights) chartHeights.value = data.chartHeights;
        recentData.value = data.recentTrips || [];
     }
  } catch (err) {
     console.error('Erreur Dashboard Stats', err);
  }
});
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
