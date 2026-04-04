<template>
  <aside class="admin-sidebar fixed top-0 left-0 h-screen w-[280px] bg-white border-r border-slate-100 flex flex-col z-50 font-plus-jakarta">
    <!-- Brand & Create Button -->
    <div class="px-6 py-8">
      <div class="flex items-center gap-3 mb-8 px-2">
        <div class="w-8 h-8 bg-slate-900 rounded-lg flex items-center justify-center text-white">
          <Zap :size="16" stroke-width="3" />
        </div>
        <span class="text-xl font-bold text-slate-900 tracking-tight">MiWa <span class="text-[10px] font-medium text-slate-400 block leading-none">Professional Plan</span></span>
      </div>
      
      <button class="w-full flex items-center justify-between px-5 py-3.5 bg-miwa-emerald text-white rounded-xl font-bold text-[13px] shadow-lg shadow-miwa-emerald/20 hover:bg-emerald-600 transition-all group">
         <div class="flex items-center gap-3">
            <Plus :size="18" stroke-width="3" />
            <span>Créer</span>
         </div>
         <span class="text-[10px] bg-white/20 px-1.5 py-0.5 rounded-md opacity-60 group-hover:opacity-100">N</span>
      </button>
    </div>

    <!-- Navigation Menu -->
    <nav class="flex-1 px-4 overflow-y-auto scrollbar-hide py-2">
      <!-- Main Group -->
      <ul class="space-y-1 mb-10">
        <li v-for="item in mainItems" :key="item.id">
          <button
            @click="$emit('item-click', item.id)"
            class="w-full flex items-center gap-3 px-4 py-2.5 rounded-xl transition-all duration-200 group relative"
            :class="activeItem === item.id ? 'bg-slate-50 text-slate-900' : 'text-slate-500 hover:bg-slate-50 hover:text-slate-900'"
          >
            <div :class="activeItem === item.id ? 'text-miwa-emerald' : 'text-slate-400 group-hover:text-slate-600'">
              <component :is="item.icon" :size="20" :stroke-width="2" />
            </div>
            <span class="text-[14px] font-bold tracking-tight">{{ item.label }}</span>
            <div v-if="activeItem === item.id" class="absolute left-[-16px] w-1 h-5 bg-miwa-emerald rounded-r-full"></div>
          </button>
        </li>
      </ul>

      <!-- Secondary Group (Sales etc) -->
      <div class="mb-4">
        <div class="flex items-center justify-between px-4 mb-3">
          <span class="text-[11px] font-black text-slate-300 uppercase tracking-widest">Opérations</span>
          <ChevronDown :size="12" class="text-slate-300" />
        </div>
        <ul class="space-y-1">
          <li v-for="item in opItems" :key="item.id">
             <button
              @click="$emit('item-click', item.id)"
              class="w-full flex items-center gap-3 px-4 py-2.5 rounded-xl transition-all duration-200 group text-slate-500 hover:bg-slate-50 hover:text-slate-900"
            >
              <div class="text-slate-400 group-hover:text-slate-600">
                <component :is="item.icon" :size="20" :stroke-width="2" />
              </div>
              <span class="text-[14px] font-bold tracking-tight">{{ item.label }}</span>
            </button>
          </li>
        </ul>
      </div>
    </nav>

    <!-- Bottom Plan Card & Profile -->
    <div class="p-6 mt-auto">
      <div class="bg-slate-50 border border-slate-100 p-5 rounded-2xl mb-6 relative overflow-hidden group">
         <div class="relative z-10">
            <h4 class="text-[13px] font-black text-slate-900 mb-1">3 jours restants !</h4>
            <p class="text-[11px] text-slate-500 font-medium mb-4 leading-snug">Sélectionnez le meilleur plan pour débloquer toutes les fonctionnalités.</p>
            <div class="w-full h-1.5 bg-slate-200 rounded-full mb-4 overflow-hidden">
               <div class="h-full bg-miwa-emerald" style="width: 75%"></div>
            </div>
            <button class="w-full py-2 bg-white border border-slate-200 rounded-lg text-[12px] font-bold text-slate-700 hover:border-miwa-emerald hover:text-miwa-emerald transition-all shadow-sm">Améliorer Plan</button>
         </div>
         <div class="absolute -right-4 -bottom-4 opacity-5 group-hover:scale-125 transition-transform">
            <Zap :size="80" />
         </div>
      </div>

      <div class="flex items-center gap-3 group cursor-pointer border-t border-slate-50 pt-6">
        <div class="w-10 h-10 rounded-xl bg-slate-900 overflow-hidden border border-slate-200 hover:scale-105 transition-transform flex items-center justify-center text-white font-black">
          EL
        </div>
        <div class="flex-1 overflow-hidden">
          <p class="text-[13px] font-bold text-slate-900 truncate tracking-tight">Edson Lawson</p>
          <p class="text-[11px] font-medium text-slate-400 truncate leading-none mt-0.5">edson@miwa.net</p>
        </div>
        <ChevronRight :size="14" class="text-slate-300 group-hover:translate-x-1 transition-transform" />
      </div>
    </div>
  </aside>
</template>

<script setup>
import { 
  Plus, Layout, CreditCard, Receipt, Users, Compass, BarChart3, Settings, ChevronDown, ChevronRight, Zap
} from 'lucide-vue-next';

defineProps({ activeItem: String });
defineEmits(['item-click']);

const mainItems = [
  { id: 'dashboard', label: 'Dashboard', icon: Layout },
  { id: 'payments', label: 'Paiements', icon: CreditCard },
  { id: 'bills', label: 'Factures', icon: Receipt },
  { id: 'users', label: 'Contacts', icon: Users },
  { id: 'itineraries', label: 'Guides', icon: Compass }
];

const opItems = [
  { id: 'analytics', label: 'Analytique', icon: BarChart3 },
  { id: 'settings', label: 'Paramètres', icon: Settings }
];
</script>

<style scoped>
.scrollbar-hide::-webkit-scrollbar { display: none; }
</style>
