<template>
  <header class="header">
    <div class="header-container">
      <div class="header-logo">
        <MiwaLogo />
      </div>
      
      <nav class="header-nav">
        <router-link to="/" class="nav-link">Accueil</router-link>
        <router-link to="/destination" class="nav-link">Destination</router-link>
        <router-link to="/experience" class="nav-link">Expérience</router-link>
        <router-link to="/planning" class="nav-link">Planning</router-link>
      </nav>
      
      <div class="header-actions">
        <button class="btn-secondary">Connexion</button>
        <button class="btn-premium">S'inscrire</button>
      </div>
    </div>
  </header>
</template>

<script setup>
import MiwaLogo from './MiwaLogo.vue';
</script>

<style scoped>
.header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  z-index: 1000;
  border-bottom: 1px solid var(--miwa-gray-100);
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 15px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.header-nav {
  display: flex;
  gap: 30px;
}

.nav-link {
  color: var(--miwa-text-dark);
  text-decoration: none;
  font-weight: 500;
  transition: color 0.3s ease;
}

.nav-link:hover,
.nav-link.router-link-active {
  color: var(--miwa-turquoise);
}

.header-actions {
  display: flex;
  gap: 15px;
}

.btn-secondary,
.btn-premium {
  padding: 10px 20px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary {
  background: transparent;
  color: var(--miwa-turquoise);
  border: 2px solid var(--miwa-turquoise);
}

.btn-premium {
  background: var(--miwa-turquoise);
  color: white;
  border: none;
}

@media (max-width: 768px) {
  .header-nav {
    display: none;
  }
  
  .header-actions {
    gap: 10px;
  }
  
  .btn-secondary,
  .btn-premium {
    padding: 8px 15px;
    font-size: 0.9rem;
  }
}
</style>
