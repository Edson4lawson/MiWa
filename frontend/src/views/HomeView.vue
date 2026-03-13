<template>
  <div class="home-view">
    <MiwaLogo />
    <BeninGallery />
  </div>
</template>

<script setup>
import MiwaLogo from '../components/MiwaLogo.vue';
import BeninGallery from '../components/BeninGallery.vue';
</script>

<style scoped>
.home-view {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
</style>
