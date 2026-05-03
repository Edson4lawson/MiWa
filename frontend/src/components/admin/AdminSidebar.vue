<template>
  <aside
    class="h-screen bg-[var(--surface-sidebar)] border-r border-[var(--border-default)] z-50 transition-all duration-300 flex flex-col shrink-0 sticky top-0 select-none"
    :class="collapsed ? 'w-16' : 'w-60'"
  >
    <!-- Logo -->
    <div class="h-16 flex items-center px-4 border-b border-[var(--border-default)] gap-3">
      <div class="w-9 h-9 rounded-xl bg-[var(--miwa-500)]/10 flex items-center justify-center shrink-0">
        <img src="../../assets/MiWa-icone.png" alt="MiWa" class="w-5 h-5 object-contain" />
      </div>
      <Transition name="fade-text">
        <span v-if="!collapsed" class="font-semibold text-white tracking-tight text-[15px]">MiWa Admin</span>
      </Transition>
      <button
        v-if="!collapsed"
        @click="toggle"
        class="ml-auto p-1.5 rounded-lg hover:bg-[rgba(255,255,255,0.06)] text-[var(--neutral-500)] transition-colors"
      >
        <PanelLeft :size="16" />
      </button>
    </div>

    <!-- Collapsed expand trigger -->
    <button
      v-if="collapsed"
      @click="toggle"
      class="absolute -right-3 top-[74px] w-6 h-6 bg-[var(--miwa-500)] rounded-full flex items-center justify-center shadow-lg hover:bg-[var(--miwa-600)] transition-colors z-50"
    >
      <PanelRight :size="12" class="text-white" />
    </button>

    <!-- Navigation -->
    <nav class="flex-1 py-4 px-2 flex flex-col gap-1 overflow-y-auto scrollbar-hide">
      <!-- Main Section -->
      <div v-if="!collapsed" class="px-3 mb-2 mt-1">
        <span class="text-[11px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Principal</span>
      </div>

      <SidebarNavItem
        v-for="item in mainItems"
        :key="item.id"
        :item="item"
        :active="activeItem === item.id"
        :collapsed="collapsed"
        @click="navigate(item.route)"
      />

      <!-- Divider -->
      <div class="my-4 mx-2 border-t border-[var(--border-default)]" />

      <!-- System Section -->
      <div v-if="!collapsed" class="px-3 mb-2">
        <span class="text-[11px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Système</span>
      </div>

      <SidebarNavItem
        v-for="item in systemItems"
        :key="item.id"
        :item="item"
        :active="activeItem === item.id"
        :collapsed="collapsed"
        @click="navigate(item.route)"
      />
    </nav>

    <!-- AI Assistant Trigger -->
    <div v-if="!collapsed" class="px-3 pb-3">
      <button
        @click="$emit('open-ai')"
        class="w-full flex items-center gap-3 px-4 py-3 rounded-xl bg-gradient-to-r from-[var(--miwa-500)]/10 to-[var(--accent-500)]/10 border border-[var(--miwa-500)]/20 text-[var(--miwa-400)] hover:from-[var(--miwa-500)]/15 hover:to-[var(--accent-500)]/15 transition-all group"
      >
        <Sparkles :size="16" class="group-hover:rotate-12 transition-transform" />
        <div class="text-left flex-1">
          <p class="text-[13px] font-medium">MiWa AI</p>
          <p class="text-[11px] text-[var(--neutral-500)]">Demander aide</p>
        </div>
      </button>
    </div>

    <!-- User Profile -->
    <div class="p-3 border-t border-[var(--border-default)]">
      <button class="flex items-center gap-3 w-full p-2.5 rounded-xl hover:bg-[rgba(255,255,255,0.04)] transition-colors group">
        <div class="w-9 h-9 rounded-xl bg-[var(--miwa-500)]/15 flex items-center justify-center shrink-0">
          <span class="text-[12px] font-semibold text-[var(--miwa-400)]">{{ userInitials }}</span>
        </div>
        <div v-if="!collapsed" class="flex-1 text-left min-w-0">
          <p class="text-[13px] font-medium text-white truncate">{{ userName }}</p>
          <p class="text-[11px] text-[var(--neutral-500)]">Super Admin</p>
        </div>
        <Settings v-if="!collapsed" :size="14" class="text-[var(--neutral-600)] group-hover:text-[var(--neutral-400)] transition-colors shrink-0" />
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { Layout, Sparkles, Compass, Users, CalendarDays, MessageSquare, BarChart3, Settings, PanelLeft, PanelRight } from 'lucide-vue-next';
import SidebarNavItem from './SidebarNavItem.vue';

const props = defineProps({ collapsed: Boolean });
const emit = defineEmits(['toggle', 'open-ai']);

const route = useRoute();
const router = useRouter();

const toggle = () => {
  emit('toggle');
  localStorage.setItem('sidebar-collapsed', JSON.stringify(!props.collapsed));
};

const activeItem = computed(() => {
  const path = route.path;
  if (path.includes('/dashboard')) return 'dashboard';
  if (path.includes('/itineraries')) return 'itineraries';
  if (path.includes('/users')) return 'users';
  if (path.includes('/reservations')) return 'reservations';
  if (path.includes('/reviews')) return 'reviews';
  if (path.includes('/analytics')) return 'analytics';
  if (path.includes('/settings')) return 'settings';
  return 'dashboard';
});

const mainItems = [
  { id: 'dashboard', label: 'Tableau de bord', icon: Layout, route: '/admin/dashboard' },
  { id: 'itineraries', label: 'Itinéraires IA', icon: Sparkles, route: '/admin/itineraries' },
  { id: 'users', label: 'Membres', icon: Users, route: '/admin/users' },
  { id: 'reservations', label: 'Réservations', icon: CalendarDays, route: '/admin/reservations' },
  { id: 'reviews', label: 'Avis', icon: MessageSquare, route: '/admin/reviews' },
];

const systemItems = [
  { id: 'analytics', label: 'Analytiques', icon: BarChart3, route: '/admin/analytics' },
  { id: 'settings', label: 'Paramètres', icon: Settings, route: '/admin/settings' },
];

const navigate = (path) => router.push(path);

const adminUser = computed(() => {
  try { return JSON.parse(localStorage.getItem('admin_user') || '{}'); } catch { return {}; }
});
const userName = computed(() => adminUser.value.name || 'Admin');
const userInitials = computed(() => {
  const name = userName.value;
  return name.split(' ').map(w => w.charAt(0)).slice(0, 2).join('').toUpperCase();
});
</script>

<style scoped>
.fade-text-enter-active, .fade-text-leave-active { transition: opacity 0.15s ease; }
.fade-text-enter-from, .fade-text-leave-to { opacity: 0; }
</style>
