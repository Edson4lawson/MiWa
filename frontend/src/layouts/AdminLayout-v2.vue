<template>
  <div class="min-h-screen bg-[#0B1220] text-[#E5E7EB] font-sans antialiased flex">
    <!-- Compact Collapsible Sidebar -->
    <AdminSidebarV2
      :collapsed="sidebarCollapsed"
      @toggle="sidebarCollapsed = !sidebarCollapsed"
    />

    <!-- Main Content Area -->
    <div class="flex-1 flex flex-col min-w-0 min-h-screen">
      <!-- Clean Header -->
      <AdminHeaderV2 />

      <!-- Page Content -->
      <main class="flex-1 p-8 overflow-auto -ml-5">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import AdminSidebarV2 from '../components/admin/AdminSidebar-v2.vue';
import AdminHeaderV2 from '../components/admin/AdminHeader-v2.vue';

const router = useRouter();
const sidebarCollapsed = ref(false);

// Check localStorage for sidebar state
onMounted(() => {
  const saved = localStorage.getItem('sidebar-collapsed');
  if (saved !== null) sidebarCollapsed.value = JSON.parse(saved);
  
  // Auth check
  const token = localStorage.getItem('admin_token');
  const user = JSON.parse(localStorage.getItem('admin_user') || '{}');
  if (!token || (user.role !== 'admin' && !user.is_admin)) {
    router.push('/admin/login');
  }
});
</script>

<style>
/* 8px Grid System Base */
html {
  font-size: 16px;
}

/* Fade Transition */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* Scrollbar - Minimal */
::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
::-webkit-scrollbar-track {
  background: #0B1220;
}
::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.15);
}
</style>
