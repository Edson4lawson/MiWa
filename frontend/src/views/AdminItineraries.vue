<template>
  <div class="itineraries-v4 animate-in fade-in duration-1000 font-plus-jakarta pb-10">
    
    <!-- Luxury Header -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-end gap-8 mb-12">
       <div>
          <div class="flex items-center gap-3 mb-3">
             <div class="w-2 h-2 bg-miwa-rivera rounded-full animate-pulse shadow-[0_0_10px_var(--miwa-rivera)]"></div>
             <span class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Moteur de Voyage IA</span>
          </div>
          <h1 class="text-4xl font-bold text-white tracking-tight mb-2 font-outfit">Itinéraires & Intelligence</h1>
          <p class="text-slate-400 font-medium text-[14px]">Supervision algorithmique et curation des circuits premium MiWa.</p>
       </div>
       <div class="flex items-center gap-4">
          <button class="px-6 py-3 bg-white/5 hover:bg-white/10 border border-white/10 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 backdrop-blur-md group">
             <Settings2 :size="16" class="group-hover:rotate-90 transition-transform duration-500" /> Paramètres IA
          </button>
       </div>
    </div>

    <!-- Metrics Matrix -->
    <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-6 mb-10">
       <div v-for="s in metrics" :key="s.label" class="glass-premium p-8 rounded-[32px] group hover:bg-white/5 transition-all duration-500 relative overflow-hidden">
          <div class="flex items-center justify-between mb-6 relative z-10">
             <div class="w-12 h-12 rounded-2xl flex items-center justify-center bg-white/5 border border-white/10 group-hover:border-miwa-rivera/30 transition-all">
                <component :is="s.icon" :size="20" class="text-white" />
             </div>
             <span class="text-[10px] font-black text-miwa-rivera uppercase tracking-widest bg-miwa-rivera/5 px-2 py-1 rounded">Live</span>
          </div>
          <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.15em] mb-1 relative z-10">{{ s.label }}</p>
          <h3 class="text-3xl font-black text-white tracking-tighter relative z-10">{{ s.value }}</h3>
       </div>
    </div>

    <!-- Intelligence Grid -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-8">
       
       <!-- Catalog Matrix -->
       <div class="xl:col-span-8 glass-premium rounded-[40px] overflow-hidden flex flex-col">
          <div class="p-8 border-b border-white/5 flex flex-col sm:row justify-between items-center gap-6 bg-white/[0.02]">
             <h2 class="text-xl font-bold text-white font-outfit uppercase tracking-tight">Bibliothèque de Circuits</h2>
             <div class="relative w-full sm:w-80 group">
                <Search class="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500 group-focus-within:text-miwa-rivera transition-all" :size="16" />
                <input 
                  type="text" 
                  placeholder="Filtrer par destination..." 
                  class="w-full pl-12 pr-4 py-3 bg-black/20 border border-white/10 rounded-2xl text-[12px] font-bold text-white outline-none focus:border-miwa-rivera transition-all font-outfit" 
                />
             </div>
          </div>

          <div class="p-8 grid grid-cols-1 md:grid-cols-2 gap-6">
            <div v-for="it in itineraries" :key="it.id" class="glass-premium p-6 rounded-[24px] border-white/5 bg-white/[0.02] hover:bg-white/5 transition-all group/card cursor-pointer">
              <div class="flex justify-between items-start mb-6">
                <span class="px-3 py-1 bg-miwa-emerald/10 text-miwa-emerald border border-miwa-emerald/20 rounded-xl text-[10px] font-black uppercase tracking-widest">{{ it.category }}</span>
                <div class="text-[10px] font-black text-slate-400 flex items-center gap-2 bg-black/30 px-3 py-1.5 rounded-lg border border-white/5">
                  <Clock :size="12" class="text-miwa-rivera" /> {{ it.duration }} JOURS
                </div>
              </div>
              
              <h4 class="text-2xl font-bold text-white mb-2 font-outfit tracking-tight group-hover/card:text-miwa-rivera transition-colors">{{ it.title }}</h4>
              <div class="flex items-center gap-2 text-[11px] font-bold text-slate-500 uppercase tracking-widest mb-6">
                <MapPin :size="12" class="text-miwa-rivera" /> {{ it.location }}
              </div>
              
              <div class="flex items-center justify-between pt-5 border-t border-white/5">
                <div class="flex items-center gap-1.5">
                   <div class="flex gap-0.5">
                      <Star v-for="i in 5" :key="i" :size="10" :class="i <= 4 ? 'text-miwa-rivera fill-miwa-rivera' : 'text-slate-700'" />
                   </div>
                   <span class="text-[12px] font-black text-white ml-1">{{ it.rating }}</span>
                </div>
                <p class="text-[10px] text-slate-500 font-bold uppercase tracking-widest">{{ it.generationCount }} Générations</p>
              </div>
            </div>
          </div>
          
          <div v-if="loading" class="p-20 flex flex-col items-center justify-center gap-4">
             <Loader2 class="animate-spin text-miwa-rivera" :size="40" />
          </div>
       </div>

       <!-- AI Status & Optimization Sidepanel -->
       <div class="xl:col-span-4 space-y-8">
          
          <!-- Neural Precision Shield -->
          <div class="glass-premium rounded-[40px] p-8 relative overflow-hidden group">
             <div class="absolute -right-4 -top-4 w-32 h-32 bg-miwa-emerald/5 rounded-full blur-3xl"></div>
             <h3 class="text-[11px] font-black uppercase tracking-[0.2em] text-slate-500 mb-8 flex items-center gap-3">
                <Cpu :size="16" class="text-miwa-emerald" /> Précision Algorithmique
             </h3>
             <div class="mb-10 text-center">
                <h4 class="text-6xl font-black text-white font-outfit tracking-tighter mb-2">99.2<span class="text-miwa-emerald text-3xl">%</span></h4>
                <div class="inline-flex items-center gap-2 px-3 py-1 bg-miwa-emerald/10 text-miwa-emerald rounded-full text-[10px] font-black uppercase">Statut Optimal</div>
             </div>
             
             <div class="space-y-6">
                <div v-for="(v, l) in {'Taux de Réponse': 94, 'Cohérence Logique': 88, 'Latence (ms)': 12}" :key="l">
                   <div class="flex justify-between mb-3 text-[11px] font-black uppercase tracking-widest">
                      <span class="text-slate-400 font-medium">{{ l }}</span> 
                      <span class="text-white">{{ l === 'Latence (ms)' ? v : v + '%' }}</span>
                   </div>
                   <div class="w-full h-1.5 bg-black/40 rounded-full overflow-hidden border border-white/5">
                     <div class="h-full bg-gradient-to-r from-miwa-rivera to-miwa-emerald transition-all duration-1000" :style="`width: ${l === 'Latence (ms)' ? 20 : v}%`"></div>
                   </div>
                </div>
             </div>
          </div>

          <!-- Activity Stream -->
          <div class="glass-premium rounded-[40px] p-8">
             <h3 class="text-[11px] font-black uppercase tracking-[0.2em] text-slate-500 mb-8 flex items-center gap-3">
               <Activity :size="16" class="text-miwa-rivera" /> Flux des Opérations
             </h3>
             <div class="space-y-6">
                <div v-for="log in logs" :key="log.id" class="flex items-start gap-4 group/log">
                   <div class="w-2 h-2 rounded-full mt-2 group-hover/log:scale-150 transition-transform shadow-[0_0_8px_var(--miwa-emerald)]" 
                        :class="log.success ? 'bg-miwa-emerald' : 'bg-red-500'"></div>
                   <div>
                     <p class="text-[14px] font-bold text-white tracking-tight leading-tight mb-1">{{ log.topic }}</p>
                     <p class="text-[10px] text-slate-500 font-bold uppercase tracking-widest">{{ log.time }}</p>
                   </div>
                </div>
             </div>
             <button class="w-full mt-10 py-4 bg-white/5 border border-white/10 text-white rounded-2xl font-black text-[10px] uppercase tracking-widest hover:bg-white hover:text-slate-950 transition-all">Voir l'historique complet</button>
          </div>
       </div>

    </div>
  </div>
</template>

<script setup>
import { Settings2, Zap, Layout, Star, MapPin, Clock, Search, Cpu, Activity, Loader2 } from 'lucide-vue-next';
import { ref, onMounted } from 'vue';
import { api } from '../services/api';

const metrics = ref([
  { label: 'Total Itinéraires', value: '...', icon: Layout },
  { label: 'Taux Conciergerie', value: '28.5%', icon: Zap },
  { label: 'Notes Globales', value: '4.8/5', icon: Star },
  { label: 'Charge Moteur', value: '14%', icon: Cpu }
]);

const itineraries = ref([]);
const loading = ref(true);

const logs = [
  { id: 1, topic: 'Génération Itinéraire Ouidah', success: true, time: 'Il y a 2 min' },
  { id: 2, topic: 'Optimisation Réservation #42', success: true, time: 'Il y a 8 min' },
  { id: 3, topic: 'Purge Cache Modèle IA-v4', success: true, time: 'Il y a 15 min' },
  { id: 5, topic: 'Connexion API Google échouée', success: false, time: 'Il y a 1h' }
];

onMounted(async () => {
  try {
     const data = await api.get('/admin/itineraries');
     if (data) {
        itineraries.value = data;
        metrics.value[0].value = itineraries.value.length;
     }
  } catch (err) {
     console.error('Erreur Itinéraires', err);
  } finally {
     loading.value = false;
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
