<template>
  <aside class="bg-gray-800 text-white w-64 min-h-screen">
    <div class="p-4">
      <div class="flex items-center">
        <div class="h-8 w-8 bg-gradient-to-r from-blue-600 to-indigo-600 rounded-full flex items-center justify-center">
          <span class="text-white font-bold text-sm">MW</span>
        </div>
        <span class="ml-2 text-lg font-semibold">Miwa Admin</span>
      </div>
    </div>
    
    <nav class="mt-8">
      <ul class="space-y-1">
        <li v-for="item in menuItems" :key="item.path">
          <router-link
            :to="item.path"
            class="flex items-center px-4 py-2 text-sm font-medium rounded-md hover:bg-gray-700 transition-colors"
            :class="{ 'bg-gray-900 text-white': $route.path === item.path }"
          >
            <span class="mr-3">{{ item.icon }}</span>
            {{ item.name }}
          </router-link>
        </li>
      </ul>
    </nav>
  </aside>
</template>

<script setup>
import { ref } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const menuItems = ref([
  { path: '/admin/dashboard', name: 'Dashboard', icon: '📊' },
  { path: '/admin/users', name: 'Utilisateurs', icon: '👥' },
  { path: '/admin/partners', name: 'Partenaires', icon: '🤝' },
  { path: '/admin/places', name: 'Lieux touristiques', icon: '🏛️' },
  { path: '/admin/reservations', name: 'Réservations', icon: '📅' },
  { path: '/admin/payments', name: 'Paiements', icon: '💳' },
  { path: '/admin/reviews', name: 'Avis', icon: '⭐' },
  { path: '/admin/analytics', name: 'Statistiques', icon: '📈' },
  { path: '/admin/settings', name: 'Paramètres', icon: '⚙️' }
])
</script>
