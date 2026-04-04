<template>
  <div class="miwa-admin-root min-h-screen bg-[#FDFDFF] font-plus-jakarta flex">
    
    <!-- Sidebar Velto Style (280px) -->
    <AdminSidebar 
      :active-item="activeMenuItem"
      @item-click="handleMenuItemClick"
    />

    <!-- Main Content Area (Offset by 280px) -->
    <div class="flex-1 ml-[280px] flex flex-col min-h-screen relative z-10">
      
      <!-- Topbar Header (Velto Style) -->
      <AdminTopbar 
        :user-name="userName"
      />

      <!-- Dashboard Body -->
      <main class="flex-1 p-8 relative">
        <router-view v-slot="{ Component }">
          <transition name="page-fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>

      <!-- Minimal Footer -->
      <footer class="px-10 py-8 text-[11px] font-bold text-slate-300 uppercase tracking-widest text-right">
         © 2024 MiWa Professional Portfolio
      </footer>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import AdminSidebar from '../components/admin/AdminSidebar.vue';
import AdminTopbar from '../components/admin/AdminTopbar.vue';

const route = useRoute();
const router = useRouter();
const userName = ref('Edson Lawson');

const activeMenuItem = computed(() => {
  const path = route.path;
  if (path.includes('dashboard')) return 'dashboard';
  if (path.includes('users')) return 'users';
  if (path.includes('reservations')) return 'reservations';
  if (path.includes('itineraries')) return 'itineraries';
  if (path.includes('reviews')) return 'reviews';
  if (path.includes('analytics')) return 'analytics';
  if (path.includes('settings')) return 'settings';
  return 'dashboard';
});

const handleMenuItemClick = (itemId) => {
  const routes = {
    'dashboard': '/admin/dashboard',
    'users': '/admin/users',
    'reservations': '/admin/reservations',
    'itineraries': '/admin/itineraries',
    'reviews': '/admin/reviews',
    'analytics': '/admin/analytics',
    'settings': '/admin/settings'
  };
  if (routes[itemId]) router.push(routes[itemId]);
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

.font-plus-jakarta { font-family: 'Plus Jakarta Sans', sans-serif; }

.page-fade-enter-active, .page-fade-leave-active { transition: all 0.2s ease-out; }
.page-fade-enter-from { opacity: 0; transform: translateY(4px); }
.page-fade-leave-to { opacity: 0; transform: translateY(-4px); }

@media (max-width: 1024px) {
  .miwa-admin-root { display: block; }
}
</style>
