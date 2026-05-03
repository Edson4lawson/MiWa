<template>
  <aside
    class="h-screen bg-[#111827] border-r border-[rgba(255,255,255,0.06)] z-50 transition-all duration-300 flex flex-col shrink-0 sticky top-0"
    :class="collapsed ? 'w-[72px]' : 'w-[240px]'"
  >
    <!-- Logo Section -->
    <div class="h-[64px] flex items-center px-5 border-b border-[rgba(255,255,255,0.06)]">
      <div class="w-10 h-10 rounded-xl bg-[#2D9CDB]/10 flex items-center justify-center shrink-0">
        <img src="../../assets/MiWa-icone.png" alt="MiWa" class="w-6 h-6 object-contain" />
      </div>
      <span v-if="!collapsed" class="ml-4 font-semibold text-white tracking-tight">MiWa Admin</span>

      <!-- Toggle Button (visible when expanded) -->
      <button
        v-if="!collapsed"
        @click="$emit('toggle')"
        class="ml-auto p-2 rounded-lg hover:bg-white/5 text-[#9CA3AF] transition-colors"
      >
        <PanelLeft :size="18" />
      </button>
    </div>
    
    <!-- Toggle Button (visible when collapsed - in header) -->
    <button
      v-if="collapsed"
      @click="$emit('toggle')"
      class="absolute -right-3 top-[70px] w-7 h-7 bg-[#2D9CDB] rounded-full flex items-center justify-center shadow-lg hover:bg-[#2D9CDB]/90 transition-colors z-50"
    >
      <PanelRight :size="14" class="text-white" />
    </button>

    <!-- Navigation -->
    <nav class="flex-1 py-5 px-3 space-y-2 overflow-y-auto">
      <!-- Main Section -->
      <div v-if="!collapsed" class="px-3 mb-3">
        <span class="text-[12px] font-medium text-[#9CA3AF] uppercase tracking-wider">Principal</span>
      </div>

      <NavItem
        v-for="item in mainItems"
        :key="item.id"
        :item="item"
        :active="activeItem === item.id"
        :collapsed="collapsed"
        @click="navigate(item.id)"
      />

      <!-- Divider -->
      <div class="my-5 border-t border-[rgba(255,255,255,0.06)]"></div>

      <!-- System Section -->
      <div v-if="!collapsed" class="px-3 mb-3">
        <span class="text-[12px] font-medium text-[#9CA3AF] uppercase tracking-wider">Système</span>
      </div>

      <NavItem
        v-for="item in systemItems"
        :key="item.id"
        :item="item"
        :active="activeItem === item.id"
        :collapsed="collapsed"
        @click="navigate(item.id)"
      />
    </nav>

    <!-- User Section -->
    <div class="p-4 border-t border-[rgba(255,255,255,0.06)]">
      <button class="flex items-center gap-4 w-full p-3 rounded-xl hover:bg-white/5 transition-colors group">
        <div class="w-9 h-9 rounded-xl bg-[#2D9CDB]/20 flex items-center justify-center shrink-0">
          <span class="text-[13px] font-semibold text-[#2D9CDB]">EL</span>
        </div>
        <div v-if="!collapsed" class="flex-1 text-left">
          <p class="text-[14px] font-medium text-white">Edson Lawson</p>
          <p class="text-[12px] text-[#9CA3AF]">Super Admin</p>
        </div>
        <Settings v-if="!collapsed" :size="16" class="text-[#9CA3AF] group-hover:text-white transition-colors" />
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { Layout, Sparkles, Compass, Users, BarChart3, Settings, PanelLeft, PanelRight } from 'lucide-vue-next';
import NavItem from './NavItem-v2.vue';

defineProps({ collapsed: Boolean });
defineEmits(['toggle']);

const route = useRoute();
const router = useRouter();

const activeItem = computed(() => {
  const path = route.path;
  if (path.includes('/dashboard')) return 'dashboard';
  if (path.includes('/itineraries')) return 'itineraries';
  if (path.includes('/experiences')) return 'experiences';
  if (path.includes('/users')) return 'users';
  if (path.includes('/analytics')) return 'analytics';
  if (path.includes('/settings')) return 'settings';
  return 'dashboard';
});

const mainItems = [
  { id: 'dashboard', label: 'Tableau de bord', icon: Layout, route: '/admin/dashboard' },
  { id: 'itineraries', label: 'Itinéraires IA', icon: Sparkles, route: '/admin/itineraries' },
  { id: 'experiences', label: 'Expériences', icon: Compass, route: '/admin/experiences' },
  { id: 'users', label: 'Membres', icon: Users, route: '/admin/users' },
];

const systemItems = [
  { id: 'analytics', label: 'Analytiques', icon: BarChart3, route: '/admin/analytics' },
  { id: 'settings', label: 'Paramètres', icon: Settings, route: '/admin/settings' },
];

const navigate = (id) => {
  const item = [...mainItems, ...systemItems].find(i => i.id === id);
  if (item) router.push(item.route);
};
</script>
