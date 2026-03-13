<template>
  <div class="miwa-logo" :class="logoClasses">
    <div class="logo-text">MiWa</div>
    <div class="logo-subtitle" v-if="showSubtitle">Voyages d'Exception</div>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  size: {
    type: String,
    default: 'medium',
    validator: (value) => ['small', 'medium', 'large', 'xlarge'].includes(value)
  },
  variant: {
    type: String,
    default: 'default',
    validator: (value) => ['default', 'white', 'turquoise'].includes(value)
  },
  showSubtitle: {
    type: Boolean,
    default: false
  }
});

const logoClasses = computed(() => {
  return {
    [props.size]: true,
    [props.variant]: true
  };
});
</script>

<style scoped>
.miwa-logo {
  display: flex;
  flex-direction: column;
  align-items: center;
  font-family: 'Outfit', sans-serif;
}

.logo-text {
  font-weight: 800;
  line-height: 1;
  background: linear-gradient(135deg, var(--miwa-turquoise), var(--miwa-violet));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

.logo-subtitle {
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--miwa-text-muted);
  margin-top: 5px;
  text-align: center;
}

/* Tailles */
.small .logo-text {
  font-size: 1.5rem;
}

.medium .logo-text {
  font-size: 2rem;
}

.large .logo-text {
  font-size: 2.5rem;
}

.xlarge .logo-text {
  font-size: 3rem;
}

.small .logo-subtitle {
  font-size: 0.7rem;
}

.medium .logo-subtitle {
  font-size: 0.8rem;
}

.large .logo-subtitle {
  font-size: 0.9rem;
}

.xlarge .logo-subtitle {
  font-size: 1rem;
}

/* Variantes */
.white .logo-text {
  background: white;
  -webkit-background-clip: text;
  color: white;
}

.white .logo-subtitle {
  color: rgba(255, 255, 255, 0.8);
}

.turquoise .logo-text {
  background: var(--miwa-turquoise);
  -webkit-background-clip: text;
  color: var(--miwa-turquoise);
}

.turquoise .logo-subtitle {
  color: var(--miwa-turquoise);
}

/* Animation */
.miwa-logo {
  transition: all 0.3s ease;
}

.miwa-logo:hover .logo-text {
  transform: scale(1.05);
}

/* Responsive */
@media (max-width: 480px) {
  .small .logo-text {
    font-size: 1.1rem;
  }
  
  .medium .logo-text {
    font-size: 1.3rem;
  }
  
  .large .logo-text {
    font-size: 1.5rem;
  }
  
  .xlarge .logo-text {
    font-size: 1.7rem;
  }
  
  .logo-subtitle {
    font-size: 0.65rem;
  }
}

@media (min-width: 481px) and (max-width: 768px) {
  .small .logo-text {
    font-size: 1.2rem;
  }
  
  .medium .logo-text {
    font-size: 1.5rem;
  }
  
  .large .logo-text {
    font-size: 1.8rem;
  }
  
  .xlarge .logo-text {
    font-size: 2rem;
  }
  
  .logo-subtitle {
    font-size: 0.7rem;
  }
}

@media (min-width: 769px) and (max-width: 1024px) {
  .small .logo-text {
    font-size: 1.4rem;
  }
  
  .medium .logo-text {
    font-size: 1.8rem;
  }
  
  .large .logo-text {
    font-size: 2.2rem;
  }
  
  .xlarge .logo-text {
    font-size: 2.5rem;
  }
  
  .logo-subtitle {
    font-size: 0.85rem;
  }
}

@media (min-width: 1025px) {
  .small .logo-text {
    font-size: 1.5rem;
  }
  
  .medium .logo-text {
    font-size: 2rem;
  }
  
  .large .logo-text {
    font-size: 2.5rem;
  }
  
  .xlarge .logo-text {
    font-size: 3rem;
  }
  
  .logo-subtitle {
    font-size: 0.8rem;
  }
}
</style>
