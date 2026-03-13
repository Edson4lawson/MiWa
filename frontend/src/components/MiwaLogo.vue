<template>
  <div class="miwa-logo">
    <div class="logo-container">
      <img src="../assets/MiWa-icone.png" alt="MiWa Logo" class="logo-image" />
      <div class="logo-text">
        <span class="logo-mi">Mi</span><span class="logo-wa">Wa</span>
      </div>
    </div>
  </div>
</template>

<script setup>
// Pas de logique nécessaire pour le logo
</script>

<style scoped>
.miwa-logo {
  display: inline-block;
}

.logo-container {
  display: flex;
  align-items: center;
  gap: 8px;
}

.logo-image {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  transition: transform 0.3s ease;
}

.logo-image:hover {
  transform: scale(1.05);
}

.logo-text {
  font-family: 'Outfit', sans-serif;
  font-size: 1.8rem;
  font-weight: 800;
  letter-spacing: -0.02em;
}

.logo-mi {
  color: var(--miwa-text-dark);
}

.logo-wa {
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
}

@media (max-width: 768px) {
  .logo-image {
    width: 32px;
    height: 32px;
  }
  
  .logo-text {
    font-size: 1.4rem;
  }
}
</style>
