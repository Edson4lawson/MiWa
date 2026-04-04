<template>
  <div class="admin-reservations-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 font-plus-jakarta">
    <!-- Header Section Elite -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div>
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Séjours Actifs</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Gestion des confirmations et paiements partenaires.</p>
      </div>
      <div class="flex items-center gap-4">
        <button class="px-8 py-3.5 bg-white border border-slate-100 rounded-2xl font-black text-[12px] uppercase tracking-widest text-slate-500 hover:bg-slate-50 transition-all shadow-sm flex items-center gap-3">
          <Calendar :size="16" /> Calendrier
        </button>
      </div>
    </div>

    <!-- KPI Mini Matrix -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8 mb-20">
      <div v-for="s in stats" :key="s.label" class="bg-white p-8 rounded-3xl border border-slate-50 shadow-sm hover:shadow-xl transition-all duration-500 group">
        <div class="flex items-center justify-between mb-4">
           <div :class="s.bg" class="w-10 h-10 rounded-xl flex items-center justify-center">
              <component :is="s.icon" :size="18" stroke-width="3" />
           </div>
           <span class="text-[12px] font-black text-slate-900">{{ s.value }}</span>
        </div>
        <p class="text-[9px] font-black text-slate-300 uppercase tracking-widest">{{ s.label }}</p>
      </div>
    </div>

    <!-- Filter Bar V3 -->
    <div class="flex items-center justify-between mb-12 gap-8 bg-slate-50 p-3 rounded-2xl border border-slate-100">
       <div class="flex items-center gap-2">
          <button v-for="f in ['Tous', 'Confirmés', 'Attente', 'Annulés']" :key="f" class="px-6 py-2.5 rounded-xl text-[11px] font-black uppercase tracking-widest transition-all" :class="f === 'Tous' ? 'bg-white text-slate-900 shadow-sm' : 'text-slate-400 hover:text-slate-600'">
            {{ f }}
          </button>
       </div>
       <div class="relative w-64 mr-2">
          <Search class="absolute left-4 top-1/2 -translate-y-1/2 text-slate-300" :size="14" />
          <input type="text" placeholder="ID Réservation..." class="w-full pl-10 pr-4 py-2.5 bg-white border border-slate-100 rounded-xl text-[12px] font-bold outline-none" />
       </div>
    </div>

    <!-- Table Reservations V3 Elite -->
    <div class="bg-white rounded-[32px] shadow-[0_30px_60px_rgba(0,0,0,0.02)] border border-slate-50 overflow-hidden">
       <table class="w-full text-left border-collapse">
          <thead>
             <tr class="bg-slate-50/20 border-b border-slate-50">
                <th class="px-10 py-8 text-[10px] font-black text-slate-300 uppercase tracking-[0.2em]">Référence</th>
                <th class="px-10 py-8 text-[10px] font-black text-slate-300 uppercase tracking-[0.2em]">Voyageur</th>
                <th class="px-10 py-8 text-[10px] font-black text-slate-300 uppercase tracking-[0.2em]">Établissement</th>
                <th class="px-10 py-8 text-[10px] font-black text-slate-300 uppercase tracking-[0.2em]">Date / Séjour</th>
                <th class="px-10 py-8 text-[10px] font-black text-slate-300 uppercase tracking-[0.2em]">Montant</th>
                <th class="px-10 py-8"></th>
             </tr>
          </thead>
          <tbody class="divide-y divide-slate-50">
             <tr v-for="res in reservations" :key="res.ref" class="hover:bg-slate-50/50 transition-all cursor-pointer group">
                <td class="px-10 py-8">
                   <span class="text-[13px] font-black text-slate-400 bg-slate-50 px-4 py-1.5 rounded-lg group-hover:bg-slate-900 group-hover:text-white transition-all uppercase">{{ res.ref }}</span>
                </td>
                <td class="px-10 py-8">
                   <p class="text-base font-black text-slate-900 mb-0.5 tracking-tight capitalize">{{ res.user }}</p>
                   <p class="text-[11px] font-bold text-slate-300 uppercase tracking-widest">{{ res.userId }}</p>
                </td>
                <td class="px-10 py-8">
                   <div class="flex items-center gap-4">
                      <div class="w-10 h-10 bg-slate-50 rounded-lg flex items-center justify-center text-miwa-rivera">
                         <MapPin :size="18" />
                      </div>
                      <div>
                         <p class="font-black text-slate-700 text-[15px] leading-none mb-1">{{ res.partner }}</p>
                         <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest">{{ res.location }}</p>
                      </div>
                   </div>
                </td>
                <td class="px-10 py-8">
                   <p class="text-[14px] font-black text-slate-700 mb-0.5 tracking-tight">{{ res.checkIn }}</p>
                   <p class="text-[10px] font-bold text-slate-300 uppercase tracking-widest">{{ res.nights }} nuits</p>
                </td>
                <td class="px-10 py-8">
                   <div class="flex flex-col items-start gap-2">
                      <span class="text-xl font-black text-slate-900 tracking-tighter">{{ res.amount }}</span>
                      <div :class="res.statusClass" class="px-3.5 py-1 rounded-full text-[9px] font-black uppercase tracking-widest border border-current opacity-80 backdrop-blur-sm">
                         {{ res.status }}
                      </div>
                   </div>
                </td>
                <td class="px-10 py-8 text-right">
                   <button class="w-10 h-10 bg-white border border-slate-100 rounded-lg flex items-center justify-center text-slate-300 hover:text-slate-900 hover:shadow-lg transition-all">
                      <ChevronRight :size="16" stroke-width="4" />
                   </button>
                </td>
             </tr>
          </tbody>
       </table>
    </div>

  </div>
</template>

<script setup>
import { Calendar, CheckCircle, Clock, MapPin, ChevronRight, Search, Wallet } from 'lucide-vue-next';

const stats = [
  { label: 'En attente', value: '18', icon: Clock, bg: 'bg-orange-50 text-orange-400' },
  { label: 'Confirmés', value: '142', icon: CheckCircle, bg: 'bg-miwa-emerald/10 text-miwa-emerald' },
  { label: 'CA Prévisionnel', value: '12K€', icon: Wallet, bg: 'bg-miwa-rivera/5 text-miwa-rivera' },
  { label: 'Taux de Succès', value: '98%', icon: CheckCircle, bg: 'bg-indigo-50 text-indigo-500' }
];

const reservations = [
  { 
    ref: 'MW-49023', user: 'Marc Lefebvre', userId: 'USR-012', partner: 'Villa Tropicale', location: 'Ouidah',
    checkIn: '15 Avr 2024', nights: 3, amount: '450,00€', status: 'Confirmé', 
    statusClass: 'bg-miwa-emerald/10 text-miwa-emerald'
  },
  { 
    ref: 'MW-49024', user: 'Sylvia Grand', userId: 'USR-883', partner: 'Resort Paradise', location: 'Cotonou',
    checkIn: '18 Avr 2024', nights: 5, amount: '1,200,00€', status: 'Attente', 
    statusClass: 'bg-orange-50 text-orange-600'
  },
  { 
    ref: 'MW-49025', user: 'Thomas Dubois', userId: 'USR-221', partner: 'Auberge Soleil', location: 'Grand-Popo',
    checkIn: '22 Avr 2024', nights: 2, amount: '210,00€', status: 'Payé', 
    statusClass: 'bg-miwa-rivera/10 text-miwa-rivera'
  },
  { 
    ref: 'MW-49026', user: 'Elena Rodriguez', userId: 'USR-404', partner: 'Z-Lodge Luxury', location: 'Calavi',
    checkIn: '02 Mai 2024', nights: 4, amount: '680,00€', status: 'Confirmé', 
    statusClass: 'bg-miwa-emerald/10 text-miwa-emerald'
  }
];
</script>

<style scoped>
.admin-reservations-v3 td { transition: all 0.3s ease; }
</style>
