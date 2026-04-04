<template>
  <nav class="top-navbar" :class="{ 'scrolled': isScrolled }">
    <div class="navbar-container">
      <!-- Logo -->
      <router-link to="/" class="logo-group">
        <img src="../assets/MiWa-icone.png" id="size" alt="">
         <!-- <div class="logo-symbol">M</div> -->
        <div class="logo-text">
          <span class="logo-mi">Mi</span><span class="logo-wa">Wa</span>
        </div>
      </router-link>

      <!-- Desktop Menu -->
      <div class="nav-menu desktop-menu">
        <router-link to="/" class="nav-link">Accueil</router-link>
        <router-link to="/destination" class="nav-link">Destination</router-link>
        <router-link to="/experience" class="nav-link">Experience</router-link>
        <router-link to="/apropos" class="nav-link">À propos</router-link>
      </div>

      <!-- Mobile Menu Toggle -->
      <button class="menu-toggle" @click="toggleMobileMenu" aria-label="Toggle menu">
        <Menu v-if="!isMobileMenuOpen" :size="24" />
        <X v-else :size="24" />
      </button>
    </div>

    <!-- Mobile Menu Dropdown -->
    <transition name="fade-menu">
      <div v-if="isMobileMenuOpen" class="mobile-menu">
        <router-link to="/" class="nav-link" @click="closeMobileMenu">Accueil</router-link>
        <router-link to="/destination" class="nav-link" @click="closeMobileMenu">Destination</router-link>
        <router-link to="/experience" class="nav-link" @click="closeMobileMenu">Experience</router-link>
        <router-link to="/apropos" class="nav-link" @click="closeMobileMenu">À propos</router-link>
      </div>
    </transition>
  </nav>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { Menu, X } from 'lucide-vue-next';

const isScrolled = ref(false);
const isMobileMenuOpen = ref(false);

const handleScroll = () => {
  isScrolled.value = window.scrollY > 50;
};

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value;
};

const closeMobileMenu = () => {
  isMobileMenuOpen.value = false;
};

onMounted(() => {
  window.addEventListener('scroll', handleScroll);
});

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<style scoped>
.top-navbar {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 2000;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  background: rgba(250, 250, 250, 0.5);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.top-navbar.scrolled {
  background: rgba(250, 250, 250, 0.95);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.navbar-container {
  max-width: 1200px; /* Augmenté de 1100px */
  margin: 0 auto;
  padding: 15px 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

/* Logo */
.logo-group {
  display: flex;
  align-items: center;
  gap: 3px;
  text-decoration: none;
  cursor: pointer;
  transition: transform 0.3s ease;
}

.logo-group:hover {
  transform: scale(1.05);
}

.logo-symbol {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  color: white;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 900;
  font-family: 'Outfit', sans-serif;
  box-shadow: 0 4px 12px rgba(45, 156, 219, 0.3);
}

#size {
  width: 4rem;
  height: 4rem;
}

.logo-text {
  font-family: 'Outfit', sans-serif;
  font-size: 1.6rem;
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

/* Navigation Menu */
.nav-menu {
  display: flex;
  gap: 40px; /* Augmenté de 32px pour plus d'espace entre les liens eux-mêmes */
  align-items: center;
  margin-left: 60px; /* Espace minimal garanti par rapport au logo */
}

.nav-link {
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 0.95rem;
  font-weight: 600;
  color: #1A1A1A; /* Noir (MiWa Text Dark) */
  text-decoration: none;
  position: relative;
  transition: all 0.3s ease;
}

.nav-link::after {
  content: '';
  position: absolute;
  bottom: -5px;
  left: 0;
  width: 0;
  height: 2px;
  background: linear-gradient(90deg, var(--miwa-rivera), var(--miwa-emerald));
  transition: width 0.3s ease;
}

.nav-link:hover,
.nav-link:focus {
  color: var(--miwa-rivera);
  outline: none;
}

.nav-link:hover::after,
.nav-link:focus::after {
  width: 100%;
}

.nav-link.router-link-active {
  color: var(--miwa-rivera);
  font-weight: 700;
}

.nav-link.router-link-active::after {
  width: 100%;
}

/* Mobile Menu Toggle */
.menu-toggle {
  display: none;
  background: none;
  border: none;
  cursor: pointer;
  color: var(--miwa-text-dark);
  transition: transform 0.3s ease;
}

.menu-toggle:hover {
  transform: scale(1.1);
}

/* Mobile Menu */
.mobile-menu {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: white;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 40px;
  z-index: 1000;
  padding: 20px;
}

.mobile-menu .nav-link {
  font-size: 2.2rem;
  font-weight: 800;
  color: #000000;
  padding: 10px 0;
  transition: all 0.3s ease;
  font-family: 'Outfit', sans-serif;
}

.mobile-menu .nav-link:hover {
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  transform: scale(1.1);
}

.mobile-menu .nav-link:hover::after {
  display: none;
}

.mobile-menu .nav-link.router-link-active {
  color: var(--miwa-emerald);
  -webkit-text-fill-color: var(--miwa-emerald); /* Reset gradient if needed */
}

/* Transitions */
.fade-menu-enter-active,
.fade-menu-leave-active {
  transition: opacity 0.4s ease, transform 0.4s ease;
}

.fade-menu-enter-from,
.fade-menu-leave-to {
  opacity: 0;
  transform: scale(1.05);
}

/* Ensure Toggle is above menu */
.menu-toggle {
  z-index: 2001; /* Above mobile-menu (1000) and navbar (2000) if needed */
}

/* Responsive Design */
@media (max-width: 768px) {
  .navbar-container {
    padding: 15px 20px;
  }

  .desktop-menu {
    display: none;
  }

  .menu-toggle {
    display: block;
  }

  .logo-text {
    font-size: 1.3rem;
  }

  .logo-symbol {
    width: 35px;
    height: 35px;
  }
}
</style>
