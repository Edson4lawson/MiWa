<template>
  <div class="users-v4 animate-in fade-in duration-1000 font-plus-jakarta pb-10">
    
    <!-- Premium Header -->
    <div class="flex flex-col xl:flex-row justify-between items-start xl:items-end gap-8 mb-12">
       <div>
          <div class="flex items-center gap-3 mb-3">
             <div class="w-2 h-2 bg-miwa-emerald rounded-full animate-pulse shadow-[0_0_10px_var(--miwa-emerald)]"></div>
             <span class="text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Gestion de la Communauté</span>
          </div>
          <h1 class="text-4xl font-bold text-white tracking-tight mb-2 font-outfit">Membres MiWa</h1>
          <p class="text-slate-400 font-medium text-[14px]">Administration des comptes voyageurs et des accès privilèges.</p>
       </div>
       <div class="flex items-center gap-4">
          <button class="px-5 py-3 bg-white/5 hover:bg-white/10 border border-white/10 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 backdrop-blur-md">
             <Download :size="16" /> Exporter Data
          </button>
          <button class="px-6 py-3 bg-miwa-emerald hover:bg-opacity-90 text-white rounded-2xl font-bold text-[12px] transition-all flex items-center gap-3 shadow-xl shadow-miwa-emerald/20">
             <Plus :size="16" stroke-width="3" /> Nouveau Membre
          </button>
       </div>
    </div>

    <!-- Stats Matrix -->
    <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-6 mb-10">
       <div v-for="s in summaryStats" :key="s.label" class="glass-premium p-8 rounded-[32px] group hover:bg-white/5 transition-all duration-500">
          <p class="text-[10px] font-bold text-slate-500 uppercase tracking-[0.2em] mb-4">{{ s.label }}</p>
          <div class="flex items-end justify-between">
             <h3 class="text-4xl font-black text-white tracking-tighter">{{ s.value }}</h3>
             <div class="text-[11px] font-black text-miwa-emerald flex items-center gap-1 bg-miwa-emerald/5 px-2 py-1 rounded-lg border border-miwa-emerald/10">
                {{ s.trend }} <TrendingUp :size="12" />
             </div>
          </div>
       </div>
    </div>

    <!-- Search & Filters -->
    <div class="glass-premium rounded-[32px] p-2 mb-8 flex flex-col xl:flex-row items-center gap-2">
       <div class="relative flex-1 group">
          <Search class="absolute left-6 top-1/2 -translate-y-1/2 text-slate-500 group-focus-within:text-miwa-rivera transition-all" :size="18" />
          <input 
            type="text" 
            placeholder="Rechercher un membre par nom ou signature email..." 
            class="w-full pl-16 pr-6 py-5 bg-transparent text-[14px] font-bold text-white outline-none placeholder:text-slate-600 transition-all font-outfit"
          />
       </div>
       <div class="flex items-center gap-2 p-2 overflow-x-auto w-full xl:w-auto scrollbar-hide bg-black/20 rounded-[24px] border border-white/5">
          <button v-for="f in ['Tous', 'Actifs', 'VIP', 'Nouveaux']" :key="f" 
             class="px-6 py-3 rounded-2xl font-black text-[10px] uppercase tracking-widest transition-all whitespace-nowrap" 
             :class="f === 'Tous' ? 'bg-white/10 text-white shadow-lg shadow-white/5' : 'text-slate-500 hover:text-white hover:bg-white/5 border border-transparent'">
             {{ f }}
          </button>
       </div>
    </div>

    <!-- Members Table -->
    <div class="glass-premium rounded-[40px] overflow-hidden">
       <div class="overflow-x-auto">
          <table class="w-full text-left border-collapse min-w-[1000px]">
             <thead>
                <tr class="bg-white/[0.02] border-b border-white/5">
                   <th class="px-10 py-6 text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Membre Pro</th>
                   <th class="px-10 py-6 text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Statut</th>
                   <th class="px-10 py-6 text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Engagement</th>
                   <th class="px-10 py-6 text-[10px] font-black text-slate-500 uppercase tracking-[0.2em]">Inscription</th>
                   <th class="px-10 py-6"></th>
                </tr>
             </thead>
             <tbody class="divide-y divide-white/5">
                <tr v-for="user in users" :key="user.id" class="hover:bg-white/[0.04] transition-all cursor-pointer group">
                   <td class="px-10 py-7">
                      <div class="flex items-center gap-5">
                         <div class="w-12 h-12 rounded-2xl bg-slate-800 border border-white/10 flex items-center justify-center font-black text-white text-[14px] group-hover:border-miwa-emerald group-hover:shadow-[0_0_15px_rgba(16,185,129,0.3)] transition-all">
                            {{ user.initials }}
                         </div>
                         <div>
                            <p class="text-[15px] font-bold text-white tracking-tight leading-tight mb-1">{{ user.name }}</p>
                            <p class="text-[11px] font-medium text-slate-500">{{ user.email }}</p>
                         </div>
                      </div>
                   </td>
                   <td class="px-10 py-7">
                      <div class="inline-flex items-center gap-3 px-4 py-1.5 bg-miwa-emerald/10 text-miwa-emerald rounded-xl text-[10px] font-black uppercase tracking-widest border border-miwa-emerald/10">
                         <div class="w-2 h-2 rounded-full bg-miwa-emerald shadow-[0_0_8px_var(--miwa-emerald)] animate-pulse"></div>
                         {{ user.status || 'Actif' }}
                      </div>
                   </td>
                   <td class="px-10 py-7">
                      <p class="text-xl font-bold text-white tracking-tight">{{ user.trips }} <span class="text-[11px] font-black text-slate-600 uppercase tracking-widest ml-1">Voyages</span></p>
                   </td>
                   <td class="px-10 py-7 text-[13px] font-bold text-slate-400 font-outfit">{{ user.joinDate }}</td>
                   <td class="px-10 py-7 text-right">
                      <button class="w-10 h-10 bg-white/5 border border-white/10 rounded-xl flex items-center justify-center text-slate-500 hover:text-white hover:border-white/20 transition-all opacity-0 group-hover:opacity-100">
                         <MoreHorizontal :size="18" />
                      </button>
                   </td>
                </tr>
             </tbody>
          </table>
       </div>
       <div v-if="loading" class="p-20 flex flex-col items-center justify-center gap-4">
          <Loader2 class="animate-spin text-miwa-rivera" :size="40" />
          <p class="text-[12px] font-black text-slate-500 uppercase tracking-widest">Synchronisation des membres...</p>
       </div>
    </div>

  </div>
</template>

<script setup>
import { Search, Plus, Download, MoreHorizontal, TrendingUp, Loader2 } from 'lucide-vue-next';
import { ref, onMounted } from 'vue';
import { api } from '../services/api';

const summaryStats = ref([
  { label: 'Explorateurs Totaux', value: '...', trend: '+12' },
  { label: 'Taux Fidélité', value: '78,4%', trend: '+2.1' },
  { label: 'Membres Actifs', value: '...', trend: '+5' },
  { label: 'Nouveaux (30j)', value: '142', trend: '+8%' }
]);

const users = ref([]);
const loading = ref(true);

onMounted(async () => {
  try {
     const data = await api.get('/admin/users');
     if (data) {
        users.value = data;
        summaryStats.value[0].value = users.value.length;
        summaryStats.value[2].value = users.value.filter(u => u.status === 'Actif' || !u.status).length;
     }
  } catch (err) {
     console.error('Erreur Membres', err);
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
.scrollbar-hide::-webkit-scrollbar { display: none; }
</style>
