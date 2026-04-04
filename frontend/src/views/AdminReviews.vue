<template>
  <div class="admin-reviews-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 font-plus-jakarta">
    <!-- Header Section V3 -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div>
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Expériences Client</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Analysez les retours d'expérience et gérez la réputation de MiWa.</p>
      </div>
      <div class="flex gap-4">
        <button class="px-8 py-4 bg-white border border-slate-100 rounded-2xl font-black text-[12px] uppercase tracking-widest text-slate-500 hover:bg-slate-50 transition-all shadow-sm flex items-center gap-3">
          <Filter :size="16" /> Modération par Score
        </button>
      </div>
    </div>

    <!-- Sentiment Dashboard V3 -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-10 mb-16">
       <div v-for="s in metrics" :key="s.label" class="bg-white p-10 rounded-[40px] border border-slate-50 shadow-sm hover:shadow-2xl transition-all duration-700 group cursor-default">
         <div class="flex items-center justify-between mb-8">
            <h3 class="text-3xl font-black text-slate-900 tracking-tighter group-hover:text-miwa-rivera transition-colors">{{ s.value }}</h3>
            <div :class="s.color" class="w-12 h-12 rounded-xl flex items-center justify-center shadow-inner group-hover:scale-110 transition-transform">
               <component :is="s.icon" :size="20" stroke-width="3" />
            </div>
         </div>
         <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest mb-4">{{ s.label }}</p>
         <div class="w-full h-1 bg-slate-50 rounded-full overflow-hidden">
           <div class="h-full bg-slate-900 transition-all duration-1000" :style="{ width: s.progress + '%' }"></div>
         </div>
       </div>
    </div>

    <!-- Review Stream V3 Elite -->
    <div class="space-y-8">
      <div v-for="review in reviews" :key="review.id" class="bg-white p-10 rounded-[48px] border border-slate-50 shadow-sm hover:shadow-2xl hover:translate-y-[-4px] transition-all duration-500 flex flex-col md:flex-row gap-12 group">
        
        <!-- Identity Pillar -->
        <div class="md:w-56 flex-shrink-0 flex flex-col items-center md:items-start text-center md:text-left">
           <div class="w-16 h-16 rounded-[24px] bg-slate-50 flex items-center justify-center font-black text-slate-400 text-xl group-hover:bg-miwa-rivera group-hover:text-white transition-all shadow-inner">
              {{ review.user.charAt(0) }}
           </div>
           <h4 class="font-black text-slate-900 text-xl tracking-tight mt-6 mb-2">{{ review.user }}</h4>
           <div class="inline-flex items-center gap-2 px-3.5 py-1.5 bg-miwa-emerald/5 text-miwa-emerald rounded-full text-[9px] font-black uppercase tracking-widest border border-miwa-emerald/10">
              <span class="w-1.5 h-1.5 rounded-full bg-miwa-emerald"></span> Verified
           </div>
        </div>

        <!-- Content Area -->
        <div class="flex-1 flex flex-col">
           <div class="flex items-center justify-between mb-8 pb-6 border-b border-slate-50">
              <div class="flex gap-1">
                 <Star v-for="i in 5" :key="i" :size="16" :class="i <= review.rating ? 'text-orange-400 fill-orange-400' : 'text-slate-100'" />
              </div>
              <span class="text-[11px] font-black text-slate-300 uppercase tracking-widest">{{ review.date }}</span>
           </div>
           <p class="text-[18px] font-black text-slate-700 tracking-tight leading-snug mb-10 group-hover:text-slate-900 transition-colors">
              "{{ review.comment }}"
           </p>
           <div class="mt-auto flex items-center justify-between">
              <div class="flex items-center gap-8">
                 <div class="flex items-center gap-2.5 text-slate-300 group-hover:text-miwa-rivera cursor-pointer transition-colors">
                    <MessageSquare :size="14" />
                    <span class="text-[11px] font-black uppercase tracking-widest">{{ review.replies }} réponses</span>
                 </div>
                 <div class="flex items-center gap-2.5 text-slate-300 group-hover:text-red-400 cursor-pointer transition-colors">
                    <Heart :size="14" />
                    <span class="text-[11px] font-black uppercase tracking-widest">{{ review.likes }} utilité</span>
                 </div>
              </div>
              <div class="flex gap-3">
                 <button class="px-6 py-2.5 bg-slate-50 text-slate-700 rounded-xl font-black text-[10px] uppercase tracking-widest hover:bg-slate-900 hover:text-white transition-all">Répondre</button>
                 <button class="px-6 py-2.5 bg-white border border-slate-100 text-red-500 rounded-xl font-black text-[10px] uppercase tracking-widest hover:bg-red-500 hover:text-white transition-all shadow-sm">Modérer</button>
              </div>
           </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Star, MessageSquare, Heart, Filter, Smile, Meh, Frown } from 'lucide-vue-next';

const metrics = [
  { label: 'Sentiment Positif', value: '88%', icon: Smile, color: 'bg-miwa-emerald/10 text-miwa-emerald', progress: 88 },
  { label: 'Modéré / Neutre', value: '10%', icon: Meh, color: 'bg-slate-50 text-slate-400', progress: 10 },
  { label: 'Alertes / Critique', value: '2%', icon: Frown, color: 'bg-red-50 text-red-500', progress: 2 }
];

const reviews = [
  { id: 1, user: 'Arnaud K.', rating: 5, date: 'Il y a 2h', comment: 'L\'expérience à Ouidah était époustouflante. L\'IA a parfaitement capté l\'aura historique de la ville.', likes: 12, replies: 0 },
  { id: 2, user: 'Sophie M.', rating: 4, date: 'Hier', comment: 'Quelques ralentissements au Parc National de la Pendjari, mais l\'itinéraire était globalement parfait.', likes: 45, replies: 2 },
  { id: 3, user: 'Bawa R.', rating: 5, date: 'Il y a 3j', comment: 'MiWa a simplifié toute la gestion logistique de notre groupe d\'amis. Un gain de temps incroyable.', likes: 8, replies: 1 }
];
</script>
