<template>
  <header class="h-[64px] bg-[#111827] border-b border-[rgba(255,255,255,0.06)] px-8 flex items-center justify-between sticky top-0 z-40">
    <!-- Left: Search -->
    <div class="flex-1 max-w-md">
      <div class="relative">
        <Search :size="18" class="absolute left-4 top-1/2 -translate-y-1/2 text-[#64748B]" />
        <input
          type="text"
          placeholder="Rechercher..."
          class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl pl-12 pr-4 ml-5 py-2.5 text-[15px] text-[#E5E7EB] placeholder-[#64748B] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
        />
        <!-- <span class="absolute right-3 top-1/2 -translate-y-1/2 text-[11px] text-[#64748B] bg-[#1F2937] px-1.5 py-0.5 rounded">
          ⌘K
        </span> -->
      </div>
    </div>
    
    <!-- Right: Actions -->
    <div class="flex items-center gap-5">
      <!-- System Status -->
      <div class="flex items-center gap-2.5 px-4 py-2 rounded-full bg-[#10B981]/10 border border-[#10B981]/20">
        <div class="w-2 h-2 rounded-full bg-[#10B981]"></div>
        <span class="text-[13px] font-medium text-[#10B981]">En ligne</span>
      </div>

      <!-- Notifications -->
      <button class="relative p-2.5 rounded-xl hover:bg-white/5 text-[#9CA3AF] hover:text-[#E5E7EB] transition-colors">
        <Bell :size="20" />
        <span class="absolute top-2 right-2 w-2.5 h-2.5 bg-[#2D9CDB] rounded-full border-2 border-[#111827]"></span>
      </button>

      <!-- Logout -->
      <button
        @click="logout"
        class="p-2.5 rounded-xl hover:bg-red-500/10 text-[#9CA3AF] hover:text-red-400 transition-colors"
      >
        <LogOut :size="20" />
      </button>
    </div>
  </header>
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
