<template>
  <header class="topbar">
    <!-- Breadcrumb -->
    <div class="breadcrumb">
      <span class="bc-home">Admin</span>
      <ChevronRight :size="13" class="bc-sep"/>
      <span class="bc-current">{{ pageTitle }}</span>
    </div>

    <!-- Right section -->
    <div class="topbar-right">
      <!-- Search trigger -->
      <button @click="$emit('open-search')" class="search-trigger">
        <Search :size="15" class="search-icon"/>
        <span>Rechercher...</span>
        <kbd>⌘K</kbd>
      </button>

      <!-- System Status -->
      <div class="status-badge">
        <span class="status-dot"/>
        <span>En ligne</span>
      </div>

      <!-- Notifications -->
      <button @click="$emit('open-notifications')" class="action-btn notif-btn">
        <Bell :size="17"/>
        <span v-if="hasNotifications" class="notif-dot"/>
      </button>

      <!-- Divider -->
      <div class="divider"/>

      <!-- Logout -->
      <button @click="logout" class="action-btn logout-btn" title="Déconnexion">
        <LogOut :size="16"/>
      </button>
    </div>
  </header>
</template>

<script setup>
import { computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { Search, Bell, LogOut, ChevronRight } from 'lucide-vue-next';

defineEmits(['open-search','open-notifications']);

const route = useRoute();
const router = useRouter();
const hasNotifications = true;

const pageTitle = computed(() => {
  const p = route.path;
  if (p.includes('/dashboard')) return 'Tableau de bord';
  if (p.includes('/itineraries')) return 'Itinéraires IA';
  if (p.includes('/users')) return 'Membres';
  if (p.includes('/reservations')) return 'Réservations';
  if (p.includes('/reviews')) return 'Avis';
  if (p.includes('/analytics')) return 'Analytiques';
  if (p.includes('/settings')) return 'Paramètres';
  return 'Admin';
});

const logout = () => {
  localStorage.removeItem('admin_token');
  localStorage.removeItem('admin_user');
  router.push('/admin/login');
};
</script>

<style scoped>
.topbar {
  height: 60px;
  background: var(--surface-sidebar);
  border-bottom: 1px solid var(--border-default);
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 40;
  flex-shrink: 0;
}

/* Breadcrumb */
.breadcrumb {
  display: flex;
  align-items: center;
  gap: 6px;
}
.bc-home {
  font-size: 13px;
  color: var(--neutral-600);
  font-weight: 500;
}
.bc-sep { color: var(--neutral-700); }
.bc-current {
  font-size: 13px;
  color: var(--neutral-300);
  font-weight: 600;
}

/* Right */
.topbar-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

/* Search trigger */
.search-trigger {
  display: flex;
  align-items: center;
  gap: 8px;
  height: 36px;
  padding: 0 14px;
  background: var(--surface-base);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-lg);
  color: var(--neutral-600);
  font-size: 13px;
  cursor: pointer;
  transition: all var(--transition-default);
  min-width: 200px;
}
.search-trigger:hover {
  border-color: var(--border-hover);
  color: var(--neutral-400);
}
.search-icon { flex-shrink: 0; }
.search-trigger span { flex: 1; text-align: left; }
.search-trigger kbd {
  font-size: 10px;
  background: var(--surface-overlay);
  border: 1px solid var(--border-default);
  border-radius: 4px;
  padding: 1px 6px;
  color: var(--neutral-600);
}

/* Status */
.status-badge {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 5px 12px;
  border-radius: var(--radius-full);
  background: var(--success-light);
  border: 1px solid var(--success-border);
  font-size: 11px;
  font-weight: 600;
  color: var(--success);
}
.status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--success);
  box-shadow: 0 0 6px rgba(16,185,129,.6);
  animation: pulse-dot 2s infinite;
}

/* Action buttons */
.action-btn {
  width: 36px; height: 36px;
  border-radius: var(--radius-md);
  background: transparent;
  border: 1px solid var(--border-default);
  color: var(--neutral-500);
  display: flex; align-items: center; justify-content: center;
  cursor: pointer;
  transition: all var(--transition-default);
  position: relative;
}
.action-btn:hover { background: rgba(255,255,255,.06); color: var(--neutral-200); border-color: var(--border-hover); }
.notif-dot {
  position: absolute;
  top: 8px; right: 8px;
  width: 7px; height: 7px;
  border-radius: 50%;
  background: var(--miwa-500);
  border: 2px solid var(--surface-sidebar);
}
.logout-btn:hover { background: var(--error-light); border-color: var(--error-border); color: var(--error); }
.divider { width: 1px; height: 24px; background: var(--border-default); }

@keyframes pulse-dot { 0%,100%{opacity:1}50%{opacity:.5} }
</style>
