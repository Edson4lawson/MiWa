<template>
  <div class="admin-users-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 ease-out font-plus-jakarta">
    <!-- V3 Elite Header -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div class="header-text">
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Communauté MiWa</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Administration des explorateurs et profils certifiés.</p>
      </div>
      <div class="flex items-center gap-4">
        <button class="px-8 py-3.5 bg-white border border-slate-100 rounded-2xl font-black text-[12px] uppercase tracking-widest text-slate-500 hover:bg-slate-50 transition-all shadow-sm flex items-center gap-3">
          <Download :size="16" /> Exporter CSV
        </button>
        <button class="px-8 py-4 bg-slate-900 text-white rounded-2xl font-black text-[12px] uppercase tracking-widest shadow-xl shadow-slate-950/20 hover:scale-[1.03] transition-all flex items-center gap-4">
           <Plus :size="18" stroke-width="4" /> Nouveau Membre
        </button>
      </div>
    </div>

    <!-- V3 Compact KPI Matrix -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8 mb-20">
      <div v-for="s in summaryStats" :key="s.label" class="bg-white p-8 rounded-3xl border border-slate-50 shadow-[0_8px_30px_rgb(0,0,0,0.03)] hover:shadow-xl transition-all duration-500 group">
        <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest mb-3">{{ s.label }}</p>
        <div class="flex items-center justify-between">
           <h3 class="text-3xl font-black text-slate-900 tracking-tighter">{{ s.value }}</h3>
           <div class="text-[11px] font-black text-miwa-emerald bg-miwa-emerald/5 px-2.5 py-1 rounded-lg">
             {{ s.trend }}
           </div>
        </div>
      </div>
    </div>

    <!-- V3 Integrated Search & Status Filter -->
    <div class="bg-white p-6 rounded-3xl border border-slate-50 shadow-sm mb-16 flex flex-col xl:flex-row items-center justify-between gap-8">
       <div class="relative w-full max-w-2xl group">
          <Search class="absolute left-6 top-1/2 -translate-y-1/2 text-slate-300 group-focus-within:text-miwa-rivera transition-all" :size="18" />
          <input 
            type="text" 
            placeholder="Rechercher par nom, email ou ID..." 
            class="w-full pl-16 pr-8 py-4 bg-slate-50 border border-slate-50 rounded-2xl text-[14px] font-bold text-slate-700 outline-none focus:bg-white focus:border-miwa-rivera/20 transition-all"
          />
       </div>
       <div class="flex items-center gap-4">
          <button v-for="f in ['Tous', 'Actifs', 'Nouveaux', 'VIP']" :key="f" class="px-6 py-3 rounded-2xl font-black text-[11px] uppercase tracking-widest transition-all" :class="f === 'Tous' ? 'bg-miwa-rivera text-white shadow-lg shadow-miwa-rivera/10' : 'text-slate-400 hover:text-slate-900 border border-transparent hover:border-slate-100'">
             {{ f }}
          </button>
       </div>
    </div>

    <!-- V3 Table SaaS Elite Style (Replacing Cards for better density) -->
    <div class="bg-white rounded-[40px] shadow-[0_30px_60px_rgba(0,0,0,0.02)] border border-slate-50 overflow-hidden">
       <table class="w-full text-left border-collapse">
          <thead>
             <tr class="bg-slate-50/50 border-b border-slate-100">
                <th class="px-10 py-8 text-[11px] font-black text-slate-400 uppercase tracking-[0.2em]">Membre</th>
                <th class="px-10 py-8 text-[11px] font-black text-slate-400 uppercase tracking-[0.2em]">Statut</th>
                <th class="px-10 py-8 text-[11px] font-black text-slate-400 uppercase tracking-[0.2em]">Séjours</th>
                <th class="px-10 py-8 text-[11px] font-black text-slate-400 uppercase tracking-[0.2em]">Inscrit le</th>
                <th class="px-10 py-8"></th>
             </tr>
          </thead>
          <tbody class="divide-y divide-slate-50">
             <tr v-for="user in users" :key="user.id" class="hover:bg-slate-50/80 transition-all cursor-pointer group">
                <td class="px-10 py-8">
                   <div class="flex items-center gap-6">
                      <div class="w-12 h-12 rounded-xl bg-slate-100 flex items-center justify-center font-black text-slate-400 text-lg group-hover:bg-miwa-rivera group-hover:text-white transition-all shadow-inner">
                         {{ user.initials }}
                      </div>
                      <div>
                         <p class="text-lg font-black text-slate-900 leading-none mb-1.5">{{ user.name }}</p>
                         <p class="text-[13px] font-bold text-slate-400">{{ user.email }}</p>
                      </div>
                   </div>
                </td>
                <td class="px-10 py-8">
                   <div class="inline-flex items-center gap-2.5 px-4 py-1.5 bg-miwa-emerald/10 text-miwa-emerald rounded-full text-[10px] font-black uppercase tracking-widest ring-1 ring-miwa-emerald/20">
                      <div class="w-2 h-2 rounded-full bg-miwa-emerald animate-pulse"></div>
                      Actif
                   </div>
                </td>
                <td class="px-10 py-8">
                   <p class="text-xl font-black text-slate-900 tracking-tighter">{{ user.trips }} <span class="text-[11px] font-black text-slate-300 uppercase tracking-widest">Voyages</span></p>
                </td>
                <td class="px-10 py-8 text-[14px] font-bold text-slate-400">{{ user.joinDate }}</td>
                <td class="px-10 py-8 text-right">
                   <button class="w-12 h-12 bg-white border border-slate-100 rounded-xl flex items-center justify-center text-slate-400 hover:text-slate-900 hover:shadow-xl transition-all">
                      <MoreHorizontal :size="18" />
                   </button>
                </td>
             </tr>
          </tbody>
       </table>
    </div>

  </div>
</template>

<script setup>
import { Search, Plus, Download, MoreHorizontal } from 'lucide-vue-next';

const summaryStats = [
  { label: 'Explorateurs', value: '12,8k', trend: '+450' },
  { label: 'Rétention', value: '78,4%', trend: '+2,1%' },
  { label: 'Actifs', value: '3,1k', trend: '+12%' },
  { label: 'Nouveaux', value: '142', trend: '+8%' }
];

const users = [
  { id: 1, name: 'Jean-Baptiste Koffi', email: 'j.koffi@email.com', initials: 'JK', joinDate: '12 Mar 2024', trips: 4 },
  { id: 2, name: 'Marie-Claire Dossou', email: 'm.claire@glory.com', initials: 'MD', joinDate: '08 Mar 2024', trips: 12 },
  { id: 3, name: 'Samuel Agbovon', email: 'sam.ag@miwa.net', initials: 'SA', joinDate: '01 Mar 2024', trips: 1 },
  { id: 4, name: 'Aicha Toure', email: 'aicha@traveler.fr', initials: 'AT', joinDate: '28 Fév 2024', trips: 7 },
  { id: 5, name: 'Paul Mensah', email: 'paul.mensah@gh.com', initials: 'PM', joinDate: '20 Fév 2024', trips: 2 }
];
</script>

<style scoped>
.admin-users-v3 td { transition: all 0.3s ease; }
</style>
