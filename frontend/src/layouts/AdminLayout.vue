<template>
  <div class="min-h-screen bg-[var(--surface-base)] text-[var(--neutral-200)] font-sans antialiased flex">
    <!-- Sidebar -->
    <AdminSidebar
      :collapsed="sidebarCollapsed"
      @toggle="sidebarCollapsed = !sidebarCollapsed"
      @open-ai="showAiPanel = true"
    />

    <!-- Main Content -->
    <div class="flex-1 flex flex-col min-w-0 min-h-screen">
      <!-- Header -->
      <AdminHeader
        @open-search="showCommandPalette = true"
        @open-notifications="showNotifications = true"
      />

      <!-- Page Content -->
      <main class="flex-1 px-12 pt-10 pb-24 overflow-auto">
        <router-view v-slot="{ Component }">
          <Transition name="page" mode="out-in">
            <component :is="Component" />
          </Transition>
        </router-view>
      </main>
    </div>

    <!-- Global Toast Container -->
    <BaseToast />

    <!-- Command Palette Modal (⌘K) -->
    <CommandPalette v-model="showCommandPalette" />
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
import AdminSidebar from '../components/admin/AdminSidebar.vue';
import AdminHeader from '../components/admin/AdminHeader.vue';
import BaseToast from '../components/ui/BaseToast.vue';
import CommandPalette from '../components/admin/CommandPalette.vue';

const router = useRouter();
const sidebarCollapsed = ref(false);
const showCommandPalette = ref(false);
const showAiPanel = ref(false);
const showNotifications = ref(false);

onMounted(() => {
  // Restore sidebar state
  const saved = localStorage.getItem('sidebar-collapsed');
  if (saved !== null) sidebarCollapsed.value = JSON.parse(saved);

  // Auth guard
  const token = localStorage.getItem('admin_token');
  const user = JSON.parse(localStorage.getItem('admin_user') || '{}');
  if (!token || (user.role !== 'admin' && !user.is_admin)) {
    router.push('/admin/login');
  }
});

// Global keyboard shortcut: ⌘K / Ctrl+K
const handleKeydown = (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
    e.preventDefault();
    showCommandPalette.value = !showCommandPalette.value;
  }
};

onMounted(() => window.addEventListener('keydown', handleKeydown));
onUnmounted(() => window.removeEventListener('keydown', handleKeydown));
</script>

<style>
.page-enter-active { transition: opacity 0.2s ease, transform 0.2s ease; }
.page-leave-active { transition: opacity 0.15s ease; }
.page-enter-from { opacity: 0; transform: translateY(8px); }
.page-leave-to { opacity: 0; }
</style>
