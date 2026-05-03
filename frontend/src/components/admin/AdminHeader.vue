<template>
  <header class="h-16 bg-[var(--surface-sidebar)] border-b border-[var(--border-default)] px-8 flex items-center justify-between sticky top-0 z-40">
    <!-- Left: Search -->
    <div class="flex-1 max-w-md">
      <button
        @click="$emit('open-search')"
        class="w-full flex items-center gap-3 bg-[var(--surface-base)] border border-[var(--border-default)] rounded-lg px-4 py-2.5 text-sm text-[var(--neutral-500)] hover:border-[var(--border-hover)] transition-colors cursor-pointer"
      >
        <Search :size="16" class="shrink-0" />
        <span class="flex-1 text-left">Rechercher...</span>
        <kbd class="hidden sm:inline-flex items-center gap-0.5 text-[11px] text-[var(--neutral-600)] bg-[var(--surface-overlay)] px-1.5 py-0.5 rounded border border-[var(--border-default)]">⌘K</kbd>
      </button>
    </div>

    <!-- Right: Actions -->
    <div class="flex items-center gap-4">
      <!-- System Status -->
      <div class="hidden lg:flex items-center gap-2 px-3 py-1.5 rounded-full bg-[var(--success-light)] border border-[var(--success-border)]">
        <span class="relative flex h-2 w-2">
          <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-[var(--success)] opacity-60"></span>
          <span class="relative inline-flex rounded-full h-2 w-2 bg-[var(--success)]"></span>
        </span>
        <span class="text-[12px] font-medium text-[var(--success)]">En ligne</span>
      </div>

      <!-- Notifications -->
      <button
        @click="$emit('open-notifications')"
        class="relative p-2.5 rounded-lg hover:bg-[rgba(255,255,255,0.06)] text-[var(--neutral-400)] hover:text-[var(--neutral-200)] transition-colors"
      >
        <Bell :size="18" />
        <span v-if="hasNotifications" class="absolute top-2 right-2 w-2 h-2 bg-[var(--miwa-500)] rounded-full border-2 border-[var(--surface-sidebar)]" />
      </button>

      <!-- Separator -->
      <div class="h-6 w-px bg-[var(--border-default)]" />

      <!-- Logout -->
      <button
        @click="logout"
        class="p-2.5 rounded-lg hover:bg-[var(--error-light)] text-[var(--neutral-400)] hover:text-[var(--error)] transition-colors"
        title="Déconnexion"
      >
        <LogOut :size="18" />
      </button>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { Search, Bell, LogOut } from 'lucide-vue-next';

defineEmits(['open-search', 'open-notifications']);

const router = useRouter();
const hasNotifications = ref(true);

const logout = () => {
  localStorage.removeItem('admin_token');
  localStorage.removeItem('admin_user');
  router.push('/admin/login');
};
</script>
