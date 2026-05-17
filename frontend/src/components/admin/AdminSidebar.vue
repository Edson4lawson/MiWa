<template>
  <aside
    class="sidebar"
    :class="collapsed ? 'collapsed' : 'expanded'"
  >
    <!-- Logo -->
    <div class="sidebar-logo">
      <div class="logo-icon">
        <img src="../../assets/MiWa-icone.png" alt="MiWa" class="logo-img" />
      </div>
      <Transition name="fade-text">
        <div v-if="!collapsed" class="logo-text">
          <span class="logo-name">MiWa</span>
          <span class="logo-tag">Admin</span>
        </div>
      </Transition>
      <button v-if="!collapsed" @click="toggle" class="collapse-btn" title="Réduire">
        <PanelLeft :size="15" />
      </button>
    </div>

    <!-- Expand button when collapsed -->
    <button v-if="collapsed" @click="toggle" class="expand-btn" title="Agrandir">
      <PanelRight :size="13" />
    </button>

    <!-- Nav -->
    <nav class="sidebar-nav">
      <div v-if="!collapsed" class="nav-section-label">Principal</div>
      <SidebarNavItem
        v-for="item in mainItems" :key="item.id"
        :item="item" :active="activeItem===item.id"
        :collapsed="collapsed"
        @click="navigate(item.route)"
      />
      <div class="nav-divider" />
      <div v-if="!collapsed" class="nav-section-label">Système</div>
      <SidebarNavItem
        v-for="item in systemItems" :key="item.id"
        :item="item" :active="activeItem===item.id"
        :collapsed="collapsed"
        @click="navigate(item.route)"
      />
    </nav>

    <!-- AI Button -->
    <Transition name="fade-text">
      <div v-if="!collapsed" class="ai-button-wrap">
        <button @click="$emit('open-ai')" class="ai-trigger">
          <div class="ai-trigger-icon">
            <Sparkles :size="15" />
          </div>
          <div class="ai-trigger-text">
            <p class="ai-trigger-name">MiWa AI</p>
            <p class="ai-trigger-sub">Demander aide</p>
          </div>
          <div class="ai-trigger-pulse" />
        </button>
      </div>
    </Transition>

    <!-- User Profile -->
    <div class="sidebar-user">
      <div class="user-avatar" :style="{background: avatarColor(userName)}">
        {{ userInitials }}
      </div>
      <Transition name="fade-text">
        <div v-if="!collapsed" class="user-info">
          <p class="user-name">{{ userName }}</p>
          <p class="user-role">Admin MiWa</p>
        </div>
      </Transition>
      <Transition name="fade-text">
        <button v-if="!collapsed" class="user-settings" @click="navigate('/admin/settings')" title="Paramètres">
          <Settings :size="14" />
        </button>
      </Transition>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { Layout, Sparkles, Users, CalendarDays, MessageSquare, BarChart3, Settings, PanelLeft, PanelRight } from 'lucide-vue-next';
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
  const p = route.path;
  if (p.includes('/dashboard')) return 'dashboard';
  if (p.includes('/itineraries')) return 'itineraries';
  if (p.includes('/users')) return 'users';
  if (p.includes('/reservations')) return 'reservations';
  if (p.includes('/reviews')) return 'reviews';
  if (p.includes('/analytics')) return 'analytics';
  if (p.includes('/settings')) return 'settings';
  return 'dashboard';
});

const mainItems = [
  { id:'dashboard', label:'Tableau de bord', icon:Layout, route:'/admin/dashboard' },
  { id:'itineraries', label:'Itinéraires IA', icon:Sparkles, route:'/admin/itineraries' },
  { id:'users', label:'Membres', icon:Users, route:'/admin/users' },
  { id:'reservations', label:'Réservations', icon:CalendarDays, route:'/admin/reservations' },
  { id:'reviews', label:'Avis', icon:MessageSquare, route:'/admin/reviews' },
];

const systemItems = [
  { id:'analytics', label:'Analytiques', icon:BarChart3, route:'/admin/analytics' },
  { id:'settings', label:'Paramètres', icon:Settings, route:'/admin/settings' },
];

const navigate = (path) => router.push(path);

const adminUser = computed(() => {
  try { return JSON.parse(localStorage.getItem('admin_user') || '{}'); } catch { return {}; }
});
const userName = computed(() => adminUser.value.name || 'Admin');
const userInitials = computed(() => userName.value.split(' ').map(w=>w[0]).slice(0,2).join('').toUpperCase());
const colors = ['#2D9CDB','#10B981','#8B5CF6','#F59E0B'];
const avatarColor = n => colors[n.charCodeAt(0) % colors.length];
</script>

<style scoped>
.sidebar {
  height: 100vh;
  background: var(--surface-sidebar);
  border-right: 1px solid var(--border-default);
  display: flex;
  flex-direction: column;
  position: sticky;
  top: 0;
  z-index: 50;
  flex-shrink: 0;
  transition: width 300ms cubic-bezier(0.4, 0, 0.2, 1);
  overflow: hidden;
}
.expanded { width: 240px; }
.collapsed { width: 64px; }

/* Logo */
.sidebar-logo {
  height: 64px;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 14px;
  border-bottom: 1px solid var(--border-default);
  flex-shrink: 0;
}
.logo-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: linear-gradient(135deg, rgba(45,156,219,.2), rgba(16,185,129,.1));
  border: 1px solid rgba(45,156,219,.25);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.logo-img { width: 20px; height: 20px; object-fit: contain; }
.logo-text { display: flex; align-items: baseline; gap: 4px; flex: 1; min-width: 0; }
.logo-name { font-size: 15px; font-weight: 700; color: #fff; letter-spacing: -.01em; }
.logo-tag { font-size: 9px; font-weight: 600; text-transform: uppercase; letter-spacing: .08em; color: var(--miwa-400); background: rgba(45,156,219,.12); padding: 1px 6px; border-radius: 4px; }
.collapse-btn {
  margin-left: auto;
  width: 28px; height: 28px;
  border-radius: 8px;
  border: 1px solid var(--border-default);
  background: none;
  color: var(--neutral-500);
  display: flex; align-items: center; justify-content: center;
  cursor: pointer;
  transition: all var(--transition-default);
  flex-shrink: 0;
}
.collapse-btn:hover { background: rgba(255,255,255,.06); color: var(--neutral-200); border-color: var(--border-hover); }

/* Expand button when collapsed */
.expand-btn {
  position: absolute;
  right: -12px;
  top: 76px;
  width: 24px; height: 24px;
  border-radius: 50%;
  background: var(--miwa-500);
  border: 2px solid var(--surface-sidebar);
  color: #fff;
  display: flex; align-items: center; justify-content: center;
  cursor: pointer;
  transition: background var(--transition-default);
  z-index: 10;
}
.expand-btn:hover { background: var(--miwa-400); }

/* Nav */
.sidebar-nav {
  flex: 1;
  padding: 12px 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
  overflow-y: auto;
  scrollbar-width: none;
}
.sidebar-nav::-webkit-scrollbar { display: none; }
.nav-section-label {
  font-size: 10px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: .08em;
  color: var(--neutral-600);
  padding: 4px 8px;
  margin: 6px 0 4px;
}
.nav-divider { height: 1px; background: var(--border-default); margin: 8px 6px; }

/* AI Button */
.ai-button-wrap { padding: 0 8px 8px; }
.ai-trigger {
  position: relative;
  width: 100%;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: 12px;
  background: linear-gradient(135deg, rgba(45,156,219,.08), rgba(16,185,129,.05));
  border: 1px solid rgba(45,156,219,.2);
  cursor: pointer;
  transition: all var(--transition-default);
  overflow: hidden;
}
.ai-trigger:hover {
  background: linear-gradient(135deg, rgba(45,156,219,.14), rgba(16,185,129,.08));
  border-color: rgba(45,156,219,.35);
}
.ai-trigger-icon {
  width: 30px; height: 30px;
  border-radius: 8px;
  background: rgba(45,156,219,.15);
  color: var(--miwa-400);
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.ai-trigger-text { text-align: left; flex: 1; }
.ai-trigger-name { font-size: 13px; font-weight: 600; color: var(--miwa-300); }
.ai-trigger-sub { font-size: 10px; color: var(--neutral-500); margin-top: 1px; }
.ai-trigger-pulse {
  position: absolute;
  right: 14px;
  width: 6px; height: 6px;
  border-radius: 50%;
  background: var(--miwa-400);
  box-shadow: 0 0 6px var(--miwa-500);
  animation: pulse-dot 2s infinite;
}

/* User */
.sidebar-user {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px;
  border-top: 1px solid var(--border-default);
  flex-shrink: 0;
}
.user-avatar {
  width: 34px; height: 34px;
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  font-size: 12px; font-weight: 700; color: #fff;
  flex-shrink: 0;
}
.user-info { flex: 1; min-width: 0; }
.user-name { font-size: 13px; font-weight: 500; color: var(--neutral-200); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.user-role { font-size: 10px; color: var(--neutral-600); margin-top: 1px; }
.user-settings {
  width: 28px; height: 28px;
  border-radius: 8px;
  background: none;
  border: 1px solid var(--border-default);
  color: var(--neutral-500);
  display: flex; align-items: center; justify-content: center;
  cursor: pointer;
  transition: all var(--transition-default);
  flex-shrink: 0;
}
.user-settings:hover { background: rgba(255,255,255,.06); color: var(--neutral-200); }

.fade-text-enter-active, .fade-text-leave-active { transition: opacity 0.15s ease; }
.fade-text-enter-from, .fade-text-leave-to { opacity: 0; }
@keyframes pulse-dot { 0%,100%{opacity:1}50%{opacity:.4} }
</style>
