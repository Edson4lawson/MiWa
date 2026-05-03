<template>
  <div class="h-20 w-full flex items-center justify-between font-plus-jakarta pointer-events-auto">
    
    <!-- Intelligent Search Block -->
    <div class="flex items-center gap-6">
      <div class="hidden lg:flex relative w-96 group">
         <div class="absolute inset-0 bg-white/[0.02] border border-white/5 rounded-2xl transition-all group-focus-within:border-miwa-rivera/30 group-focus-within:bg-white/[0.05] shadow-inner"></div>
         <Search class="absolute  my-4 left-4 top-1/2 -translate-y-1/2 text-slate-500 group-focus-within:text-miwa-rivera transition-all" :size="16" stroke-width="2" />
         <input 
           type="text" 
           placeholder="Rechercher une commande, un membre..." 
           class="w-full pl-12 pr-4 py-3 bg-transparent text-[13px] font-bold text-white outline-none relative z-10 placeholder:text-slate-600 transition-all font-outfit"
         />
         <div class="absolute right-4 top-1/2 -translate-y-1/2 px-1.5 py-0.5 bg-white/5 border border-white/10 rounded text-[10px] font-black text-slate-500 tracking-widest uppercase">Alt + K</div>
      </div>
    </div>

    <!-- Status & Utilities Grid -->
    <div class="flex items-center gap-8">
      
      <!-- Live Status Shield -->
      <div class="hidden xl:flex items-center gap-3 px-4 py-2 bg-miwa-emerald/5 border border-miwa-emerald/10 rounded-xl">
         <div class="relative">
           <div class="w-2 h-2 bg-miwa-emerald rounded-full"></div>
           <div class="absolute inset-0 bg-miwa-emerald rounded-full animate-ping opacity-60"></div>
         </div>
         <span class="text-[10px] font-black tracking-[0.1em] uppercase text-miwa-emerald">Système Optimisé</span>
      </div>

      <!-- Action Utility Buttons -->
      <div class="flex items-center gap-3">
         <button class="relative w-11 h-11 flex items-center justify-center text-slate-400 hover:text-white hover:bg-white/5 rounded-xl transition-all border border-white/5 shadow-sm group">
            <Bell :size="18" stroke-width="2" />
            <div class="absolute top-2.5 right-2.5 w-2 h-2 bg-miwa-rivera rounded-full border-2 border-[#020617] group-hover:scale-125 transition-transform"></div>
         </button>
         
         <div class="h-8 w-[1px] bg-white/5 mx-1"></div>

         <button @click="logout" class="w-11 h-11 flex items-center justify-center text-slate-400 hover:text-red-400 hover:bg-red-500/5 rounded-xl transition-all border border-white/5 group">
            <LogOut :size="18" stroke-width="2" class="group-hover:translate-x-1 transition-transform" />
         </button>
      </div>

    </div>
  </div>
</template>

<script setup>
import { Search, Bell, LogOut } from 'lucide-vue-next';
import { useRouter } from 'vue-router';

const router = useRouter();

const logout = () => {
    localStorage.removeItem('admin_token');
    localStorage.removeItem('admin_user');
    router.push('/admin/login');
};
</script>

<style scoped>
.font-outfit { font-family: 'Outfit', sans-serif; }
</style>
