
<template>
  <div id="app">
    <TopNavbar v-if="!isAdminRoute" />
    <router-view v-slot="{ Component }">
      <transition name="fade" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import { useTripStore } from './store/tripStore';
import TopNavbar from './components/TopNavbar.vue';

const route = useRoute();
const tripStore = useTripStore();
const isAdminRoute = computed(() => route.path.startsWith('/admin'));

onMounted(() => {
  tripStore.restoreFromStorage();
});
</script>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

#app {
  min-height: 100vh;
}
</style>

