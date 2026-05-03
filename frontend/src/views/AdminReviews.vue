<template>
  <div class="reviews-v4 animate-in fade-in duration-1000 font-plus-jakarta pb-10">
    
    <!-- Premium Header -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-end gap-8 mb-12">
       <div>
          <div class="flex items-center gap-3 mb-3">
             <div class="w-2 h-2 bg-miwa-emerald rounded-full animate-pulse shadow-[0_0_10px_var(--miwa-emerald)]"></div>
             <span class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Réputation & Feedback</span>
          </div>
          <h1 class="text-4xl font-bold text-white tracking-tight mb-2 font-outfit">Expériences Client</h1>
          <p class="text-slate-400 font-medium text-[14px]">Analyse sémantique et gestion de la satisfaction des membres MiWa.</p>
       </div>
       <div class="flex items-center gap-4">
          <button class="px-6 py-3 bg-white/5 hover:bg-white/10 border border-white/10 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 backdrop-blur-md group">
             <Filter :size="16" /> Modération Flux
          </button>
       </div>
    </div>

    <!-- Sentiment Dashboard -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
       <div v-for="s in metrics" :key="s.label" class="glass-premium p-8 rounded-[32px] group transition-all duration-500 hover:bg-white/5 relative overflow-hidden">
          <div class="absolute -right-4 -top-4 w-24 h-24 bg-white/[0.02] rounded-full blur-2xl"></div>
          <div class="flex items-center justify-between mb-8 relative z-10">
             <h3 class="text-4xl font-black text-white tracking-tighter group-hover:text-miwa-emerald transition-colors">{{ s.value }}</h3>
             <div :class="s.color" class="w-12 h-12 rounded-2xl flex items-center justify-center border border-white/10 bg-white/5 group-hover:scale-110 transition-transform">
                <component :is="s.icon" :size="22" stroke-width="2" />
             </div>
          </div>
          <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.2em] mb-4 relative z-10">{{ s.label }}</p>
          <div class="w-full h-1 bg-black/40 rounded-full overflow-hidden border border-white/5 relative z-10">
            <div class="h-full bg-gradient-to-r from-miwa-rivera to-miwa-emerald opacity-90 transition-all duration-1000" :style="{ width: s.progress + '%' }"></div>
          </div>
       </div>
    </div>

    <!-- Review Stream -->
    <div class="space-y-8">
      <div v-if="loading" class="flex flex-col items-center justify-center py-20 gap-4">
         <Loader2 class="animate-spin text-miwa-rivera" :size="40" />
         <p class="text-[11px] font-black text-slate-500 uppercase tracking-widest">Chargement des avis vérifiés...</p>
      </div>
      
      <div v-else v-for="review in reviews" :key="review.id" class="glass-premium p-10 rounded-[40px] group transition-all duration-500 hover:bg-white/5 flex flex-col xl:flex-row gap-10">
        
        <!-- Identity Section -->
        <div class="xl:w-64 flex-shrink-0 flex flex-col items-center xl:items-start">
           <div class="w-16 h-16 rounded-3xl bg-slate-800 border border-white/10 flex items-center justify-center font-black text-white text-xl group-hover:border-miwa-emerald group-hover:shadow-[0_0_20px_rgba(16,185,129,0.2)] transition-all">
              {{ review.user.charAt(0) }}
           </div>
           <h4 class="font-bold text-white text-xl tracking-tight mt-6 mb-2 font-outfit">{{ review.user }}</h4>
           <div class="inline-flex items-center gap-3 px-3 py-1 bg-miwa-emerald/10 text-miwa-emerald rounded-full text-[10px] font-black uppercase tracking-widest border border-miwa-emerald/10">
              <span class="w-1.5 h-1.5 rounded-full bg-miwa-emerald animate-pulse"></span> Membre Vérifié
           </div>
        </div>

        <!-- Feedback Content -->
        <div class="flex-1 flex flex-col">
           <div class="flex items-center justify-between mb-8 pb-5 border-b border-white/5">
              <div class="flex gap-1.5">
                 <Star v-for="i in 5" :key="i" :size="16" :class="i <= review.rating ? 'text-miwa-rivera fill-miwa-rivera' : 'text-slate-800'" />
              </div>
              <span class="text-[11px] font-black text-slate-600 uppercase tracking-widest font-outfit">{{ review.date }}</span>
           </div>
           <p class="text-[18px] font-medium text-slate-300 tracking-tight leading-relaxed mb-10 group-hover:text-white transition-colors italic">
              "{{ review.comment }}"
           </p>
           <div class="mt-auto flex flex-col sm:flex-row items-center justify-between gap-6 pt-4">
              <div class="flex items-center gap-8">
                 <div class="flex items-center gap-3 text-slate-500 hover:text-miwa-rivera cursor-pointer transition-colors group/utility">
                    <MessageSquare :size="16" stroke-width="2.5" />
                    <span class="text-[11px] font-black uppercase tracking-widest">{{ review.replies }} Réponses</span>
                 </div>
                 <div class="flex items-center gap-3 text-slate-500 hover:text-miwa-emerald cursor-pointer transition-colors group/utility">
                    <Heart :size="16" stroke-width="2.5" />
                    <span class="text-[11px] font-black uppercase tracking-widest">{{ review.likes }} Likes</span>
                 </div>
              </div>
              <div class="flex gap-3 w-full sm:w-auto">
                 <button class="flex-1 px-6 py-3 bg-white/5 border border-white/10 text-white rounded-2xl font-black text-[10px] uppercase tracking-widest hover:bg-white hover:text-slate-950 transition-all">Répondre</button>
                 <button class="px-4 py-3 bg-red-500/5 border border-red-500/10 text-red-400 rounded-2xl font-black text-[10px] uppercase tracking-widest hover:bg-red-500 hover:text-white transition-all">Modérer</button>
              </div>
           </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Star, MessageSquare, Heart, Filter, Smile, Meh, Frown, Loader2 } from 'lucide-vue-next';
import { ref, onMounted } from 'vue';
import { api } from '../services/api';

const metrics = ref([
  { label: 'Sentiment Positif', value: '88%', icon: Smile, color: 'text-miwa-emerald', progress: 88 },
  { label: 'Neutre / Modéré', value: '10%', icon: Meh, color: 'text-slate-500', progress: 10 },
  { label: 'Critique / Alertes', value: '2%', icon: Frown, color: 'text-red-400', progress: 2 }
]);

const reviews = ref([]);
const loading = ref(true);

onMounted(async () => {
  try {
     const data = await api.get('/admin/reviews');
     if (data) {
        reviews.value = data;
     }
  } catch (err) {
     console.error('Erreur Avis', err);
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
