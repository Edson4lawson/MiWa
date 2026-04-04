<template>
  <header class="admin-topbar sticky top-0 z-40 bg-white border-b border-slate-100 flex items-center justify-between px-10 h-[72px] font-plus-jakarta">
    
    <!-- Left Section: Intelligent Search Cluster -->
    <div class="flex items-center gap-4 flex-1">
      <button class="flex items-center gap-3 px-4 py-2 bg-slate-50 border border-slate-100 rounded-xl text-[12px] font-bold text-slate-500 hover:bg-slate-100 transition-all border-dashed shadow-sm">
        <Sparkles :size="16" class="text-miwa-emerald" />
        <span>Ask MiWa-AI</span>
      </button>
      
      <div class="relative w-80 group ml-2">
         <Search class="absolute left-4 top-1/2 -translate-y-1/2 text-slate-300 group-focus-within:text-slate-900 transition-all" :size="16" stroke-width="2.5" />
         <input 
           type="text" 
           placeholder="Search anything..." 
           class="w-full pl-11 pr-5 py-2.5 bg-white border border-transparent rounded-xl text-[14px] font-medium text-slate-700 outline-none focus:bg-slate-50 transition-all"
         />
      </div>
    </div>

    <!-- Right Section: Global Status & Utilities -->
    <div class="flex items-center gap-6">
      
      <!-- Last Update Indicator -->
      <div class="flex items-center gap-2.5 text-slate-400 group cursor-default pr-6 border-r border-slate-100">
         <Check :size="16" class="text-miwa-emerald" stroke-width="3" />
         <span class="text-[12px] font-bold tracking-tight">Last updated now</span>
      </div>

      <!-- Quick Action Utilities -->
      <div class="flex items-center gap-3">
         <button class="w-10 h-10 flex items-center justify-center text-slate-400 hover:text-slate-900 hover:bg-slate-50 rounded-xl transition-all">
            <Share2 :size="18" />
         </button>
         <button class="w-10 h-10 flex items-center justify-center text-slate-400 hover:text-slate-900 hover:bg-slate-50 rounded-xl transition-all relative">
            <Bell :size="18" />
            <div class="absolute top-3 right-3 w-1.5 h-1.5 bg-red-400 border border-white rounded-full"></div>
         </button>
         <button class="w-10 h-10 flex items-center justify-center text-slate-400 hover:text-slate-900 hover:bg-slate-50 rounded-xl transition-all">
            <HelpCircle :size="18" />
         </button>
      </div>

    </div>
  </header>
</template>

<script setup>
import { Sparkles, Search, Check, Share2, Bell, HelpCircle } from 'lucide-vue-next';

defineEmits(['menu-click']);
</script>

<style scoped>
.admin-topbar {
  transition: all 0.3s cubic-bezier(0.165, 0.84, 0.44, 1);
}
</style>
