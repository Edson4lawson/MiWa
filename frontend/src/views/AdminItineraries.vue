<template>
  <div class="itineraries-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 font-plus-jakarta">
    <!-- Header V3 -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div>
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Intelligence AI</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Analyse des performances et de la diversité du moteur de recommandation.</p>
      </div>
      <div class="flex gap-4">
        <button class="px-8 py-4 bg-slate-900 text-white rounded-2xl font-black text-[12px] uppercase tracking-widest shadow-xl shadow-slate-950/20 hover:scale-[1.03] transition-all flex items-center gap-4 group">
           <Settings2 :size="18" stroke-width="3" /> Configuration IA
        </button>
      </div>
    </div>

    <!-- Health Stats Matrix V3 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8 mb-20">
      <div v-for="s in metrics" :key="s.label" class="bg-white p-8 rounded-3xl border border-slate-50 shadow-sm hover:shadow-xl transition-all duration-500 group">
        <div class="flex items-center gap-4 mb-4">
           <div :class="s.color" class="w-10 h-10 rounded-xl flex items-center justify-center shadow-inner group-hover:scale-110 transition-transform">
              <component :is="s.icon" :size="18" stroke-width="3" />
           </div>
           <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest">{{ s.label }}</p>
        </div>
        <h3 class="text-3xl font-black text-slate-900 tracking-tighter">{{ s.value }}</h3>
        <p class="text-[11px] font-black text-miwa-emerald mt-2 flex items-center gap-1.5">+{{ s.growth }}% évolution</p>
      </div>
    </div>

    <!-- Itinerary Insights Area -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-10">
      
      <!-- List View: Highly Generated Plans -->
      <div class="xl:col-span-8">
        <div class="bg-white p-12 rounded-[40px] shadow-[0_30px_60px_rgba(0,0,0,0.02)] border border-slate-50">
           <div class="flex items-center justify-between mb-12">
              <h2 class="text-2xl font-black text-slate-900 tracking-tight leading-none mb-0">Plans les plus populaires</h2>
              <div class="relative w-64">
                <Search class="absolute left-6 text-slate-300" :size="14" />
                <input type="text" placeholder="Rechercher voyage..." class="w-full pl-14 pr-6 py-3.5 bg-slate-50 border border-slate-50 rounded-2xl text-[12px] font-bold outline-none" />
              </div>
           </div>

           <div class="grid grid-cols-1 md:grid-cols-2 gap-10">
             <div v-for="it in itineraries" :key="it.id" class="itinerary-card group cursor-pointer hover:translate-y-[-5px] transition-all duration-500">
               <div class="h-60 bg-slate-100 rounded-3xl mb-6 relative overflow-hidden shadow-sm group-hover:shadow-2xl transition-all">
                 <div class="absolute inset-0 bg-gradient-to-t from-slate-900/40 to-transparent"></div>
                 <div class="absolute bottom-6 left-6 right-6 flex justify-between items-center">
                   <span class="px-4 py-1.5 bg-white/95 backdrop-blur-md rounded-xl text-[9px] font-black uppercase tracking-widest text-slate-900">{{ it.category }}</span>
                   <div class="px-3.5 py-1.5 bg-black/40 backdrop-blur-md rounded-xl text-[9px] font-black text-white uppercase tracking-widest flex items-center gap-2">
                     <Clock :size="10" /> {{ it.duration }} jours
                   </div>
                 </div>
               </div>
               <h4 class="text-xl font-black text-slate-900 tracking-tight leading-none mb-2">{{ it.title }}</h4>
               <p class="text-[12px] text-slate-400 font-bold uppercase tracking-widest flex items-center gap-2 mb-4">
                 <MapPin :size="14" stroke-width="3" /> {{ it.location }}
               </p>
               <div class="flex items-center justify-between pt-4 border-t border-slate-50">
                 <div class="flex items-center gap-1.5 font-black text-[13px] text-slate-800"><Star :size="14" class="text-orange-400 fill-orange-400" /> {{ it.rating }}</div>
                 <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest leading-none">{{ it.generationCount }} gén.</p>
               </div>
             </div>
           </div>
        </div>
      </div>

      <!-- AI Status & Metadata Panel -->
      <div class="xl:col-span-4 space-y-10">
         <div class="bg-indigo-900 p-10 rounded-[40px] text-white relative overflow-hidden group">
            <div class="absolute -right-16 -top-16 opacity-10 group-hover:rotate-12 transition-all duration-1000">
              <Cpu :size="200" stroke-width="1.5" />
            </div>
            <h3 class="text-[9px] font-black uppercase tracking-[0.3em] text-indigo-300 mb-10 relative z-10">Performance IA</h3>
            <div class="mb-14 relative z-10">
               <h4 class="text-5xl font-black mb-3">99.2%</h4>
               <p class="text-indigo-400 font-black text-[10px] uppercase tracking-[0.2em] leading-none mb-0 leading-none">Précision Moyenne du Modèle</p>
            </div>
            <div class="space-y-6 relative z-10">
               <div v-for="l in ['Taux de Conversion IT', 'Temps Réponse']" :key="l">
                  <div class="flex justify-between items-center mb-4"><span class="text-[11px] font-black text-indigo-300 uppercase tracking-widest">{{ l }}</span> <span class="text-[10px] font-bold">Excellent</span></div>
                  <div class="w-full h-1.5 bg-white/10 rounded-full overflow-hidden">
                    <div class="h-full bg-white opacity-80" style="width: 88%"></div>
                  </div>
               </div>
            </div>
         </div>

         <div class="bg-white p-10 rounded-[40px] border border-slate-100 shadow-sm shadow-slate-900/5 min-h-[300px]">
            <h3 class="text-[9px] font-black uppercase tracking-[0.3em] text-slate-300 mb-10">Tâches de fond</h3>
            <div class="space-y-8">
               <div v-for="log in logs" :key="log.id" class="flex items-start gap-4">
                  <div class="w-2.5 h-2.5 rounded-full mt-1.5 shadow-[0_0_8px_rgba(45,156,219,0.3)] transition-all group-hover:scale-125" :class="log.success ? 'bg-miwa-emerald' : 'bg-red-400'"></div>
                  <div>
                    <p class="text-[15px] font-black text-slate-900 tracking-tight leading-none mb-1.5">{{ log.topic }}</p>
                    <p class="text-[9px] font-bold text-slate-300 uppercase tracking-widest leading-none">{{ log.time }}</p>
                  </div>
               </div>
            </div>
         </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { Settings2, Zap, Layout, Star, MapPin, Clock, Search, Cpu } from 'lucide-vue-next';

const metrics = [
  { label: 'Total Itinéraires', value: '1,492', icon: Layout, color: 'bg-indigo-50 text-indigo-500', growth: 12 },
  { label: 'Taux de Conversion', value: '28.5%', icon: Zap, color: 'bg-miwa-rivera/5 text-miwa-rivera', growth: 5 },
  { label: 'Notes Client', value: '4.8/5', icon: Star, color: 'bg-orange-50 text-orange-400', growth: 1 },
  { label: 'Charge CPU', value: '14%', icon: Cpu, color: 'bg-miwa-emerald/10 text-miwa-emerald', growth: -2 }
];

const itineraries = [
  { id: 1, title: 'Bénin Mythique', location: 'Ouidah - Abomey', category: 'CULTURE', duration: 7, rating: 4.9, generationCount: 245 },
  { id: 2, title: 'Évasion Lagunaire', location: 'Grand-Popo', category: 'DÉTENTE', duration: 4, rating: 4.7, generationCount: 189 },
  { id: 3, title: 'Expédition Pendjari', location: 'Tanguieta', category: 'SAFARI', duration: 5, rating: 4.8, generationCount: 156 }
];

const logs = [
  { id: 1, topic: 'Requête Ouidah (Vaudou)', success: true, time: '2 MIN AGO' },
  { id: 2, topic: 'Requête Nature (Pendjari)', success: true, time: '8 MIN AGO' },
  { id: 3, topic: 'Cache Purge Complete', success: true, time: '15 MIN AGO' },
  { id: 4, topic: 'Indexation DB MySQL', success: true, time: '45 MIN AGO' }
];
</script>
