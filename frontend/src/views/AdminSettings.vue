<template>
  <div class="settings-v3 animate-in fade-in slide-in-from-bottom-5 duration-1000 font-plus-jakarta">
    <!-- Header V3 Elite -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-16">
      <div class="header-text-cluster">
        <h1 class="text-4xl font-extrabold text-slate-900 tracking-tight mb-2">Configuration Système</h1>
        <p class="text-slate-500 font-bold text-lg leading-none">Identité visuelle, moteur IA et infrastructure stratégique.</p>
      </div>
      <div class="flex gap-4">
        <button class="px-10 py-4 bg-slate-900 text-white rounded-2xl font-black text-[12px] uppercase tracking-widest shadow-xl shadow-slate-950/20 hover:scale-[1.03] transition-all flex items-center gap-4 group">
          <Save :size="18" class="group-hover:rotate-12 transition-transform" /> 
          Sauvegarder Tout
        </button>
      </div>
    </div>

    <!-- Strategy Board V3 Elite -->
    <div class="grid grid-cols-1 xl:grid-cols-2 gap-10 mb-16">
      
      <!-- Identity & Master Brand Module -->
      <div class="bg-white p-12 rounded-[40px] border border-slate-50 shadow-sm hover:shadow-2xl transition-all duration-700">
         <div class="flex items-center gap-4 mb-10 pb-8 border-b border-slate-50 overflow-hidden">
            <div class="w-12 h-12 bg-miwa-rivera/10 text-miwa-rivera rounded-xl flex items-center justify-center shadow-inner group-hover:scale-110 transition-transform">
               <Zap :size="20" stroke-width="3" />
            </div>
            <h3 class="font-black text-2xl text-slate-900 tracking-tight">Identité MiWa Plateforme</h3>
         </div>
         
         <div class="space-y-8">
            <div class="input-block">
               <p class="text-[10px] uppercase font-black text-slate-300 tracking-[0.2em] mb-4">Nom de la Plateforme SaaS</p>
               <input type="text" value="MiWa Admin Dashboard" class="w-full bg-slate-50/50 border border-slate-100/50 p-4.5 rounded-2xl font-bold text-[14px] outline-none focus:ring-8 focus:ring-miwa-rivera/5 focus:bg-white focus:border-miwa-rivera/10 transition-all text-slate-700" />
            </div>
            <div class="input-block">
               <p class="text-[10px] uppercase font-black text-slate-300 tracking-[0.2em] mb-4">Couleur Maîtresse d'Accent</p>
               <div class="flex items-center gap-6">
                  <input type="text" value="#2D9CDB (MiWa Rivera)" class="flex-1 bg-slate-50/50 border border-slate-100/50 p-4.5 rounded-2xl font-bold text-[14px] outline-none text-slate-500" disabled />
                  <div class="w-14 h-14 bg-miwa-rivera rounded-2xl border-4 border-white shadow-lg"></div>
               </div>
            </div>
         </div>
      </div>

      <!-- AI Strategy & Advanced Intelligence -->
      <div class="bg-indigo-950 p-12 rounded-[40px] text-white relative overflow-hidden group shadow-2xl transition-all duration-700 border border-white/5">
         <div class="absolute -right-20 -top-10 opacity-10 group-hover:rotate-12 transition-all">
            <Cpu :size="200" stroke-width="1.5" />
         </div>
         <div class="flex items-center gap-4 mb-10 pb-8 border-b border-white/5 relative z-10">
            <div class="w-12 h-12 bg-miwa-rivera rounded-xl flex items-center justify-center shadow-lg shadow-miwa-rivera/20">
               <Cpu :size="20" stroke-width="3" />
            </div>
            <h3 class="font-black text-2xl tracking-tight">Moteur MiWa Intelligence</h3>
         </div>
         
         <div class="space-y-8 relative z-10">
            <div class="input-block">
               <p class="text-[10px] uppercase font-black text-white/30 tracking-[0.2em] mb-4">Modèle de Fond (Stratégique)</p>
               <div class="relative">
                  <select class="w-full bg-white/5 border border-white/5 p-4.5 rounded-2xl font-bold text-[14px] outline-none appearance-none hover:bg-white/10 transition-all">
                     <option>MiWa-Custom-Model (Optimisé)</option>
                     <option>Ensemble GPT-4 + Calavi-1</option>
                  </select>
               </div>
            </div>
            <div class="input-block">
               <p class="text-[10px] uppercase font-black text-white/30 tracking-[0.2em] mb-4">Agressivité & Créativité de l'Hébergement</p>
               <div class="pt-2">
                  <div class="h-1.5 w-full bg-white/10 rounded-full relative overflow-visible">
                     <div class="h-full bg-miwa-rivera w-[75%] rounded-full shadow-[0_0_15px_var(--miwa-rivera)] opacity-90"></div>
                     <div class="absolute -top-1.5 left-[75%] w-4.5 h-4.5 bg-white rounded-full shadow-2xl scale-125"></div>
                  </div>
                  <p class="text-[10px] font-black text-white/40 mt-3 uppercase tracking-widest text-right">Focus Découverte Émeraude (75%)</p>
               </div>
            </div>
         </div>
      </div>

    </div>

    <!-- Infrastructure & Zone Critique V3 -->
    <div class="bg-white p-12 rounded-[48px] border border-slate-50 shadow-sm relative overflow-hidden group hover:shadow-2xl transition-all duration-1000">
      <div class="flex items-center gap-4 mb-12 border-b border-slate-50 pb-8">
         <div class="w-12 h-12 bg-red-50 text-red-500 rounded-xl flex items-center justify-center">
            <ShieldAlert :size="20" stroke-width="3" />
         </div>
         <h3 class="font-black text-2xl text-slate-900 tracking-tight">Infrastructure & Zone Critique</h3>
      </div>
      
      <div class="grid grid-cols-1 md:grid-cols-2 gap-10">
         <div class="p-8 bg-slate-50 border border-slate-50 rounded-[32px] flex items-center justify-between group-hover:bg-white hover:shadow-xl transition-all duration-700">
            <div>
               <p class="font-black text-slate-700 text-lg mb-0.5 tracking-tight leading-none mb-1">Maintenance Globale</p>
               <p class="text-[11px] font-black text-slate-400 uppercase tracking-widest leading-none">Désactiver l'accès utilisateur publique</p>
            </div>
            <div class="w-14 h-8 bg-slate-200 rounded-full relative p-1 cursor-pointer hover:bg-slate-300 transition-colors">
               <div class="w-6 h-6 bg-white rounded-full shadow-xl"></div>
            </div>
         </div>
         <div class="p-8 bg-red-50/50 border border-red-100/50 rounded-[32px] flex items-center justify-between group/red transition-all cursor-pointer hover:bg-red-500 hover:text-white group">
            <div>
               <p class="font-black text-red-600 group-hover:text-white text-lg mb-0.5 tracking-tight leading-none mb-1">Purger les Caches</p>
               <p class="text-[11px] font-black text-red-400 group-hover:text-white/70 uppercase tracking-widest leading-none">Réinitialiser les calculs IA & Stats</p>
            </div>
            <button class="w-10 h-10 bg-white border border-red-100 rounded-xl flex items-center justify-center text-red-500 group-hover:bg-red-600 group-hover:text-white group-hover:border-transparent transition-all">
               <ChevronRight :size="16" stroke-width="4" />
            </button>
         </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Save, Zap, Cpu, ShieldAlert, ChevronRight } from 'lucide-vue-next';
</script>

<style scoped>
.font-plus-jakarta { font-family: 'Plus Jakarta Sans', sans-serif; }
</style>
