<template>
  <div class="flow-card" :class="{ selected: isSelected }">
    <div class="flow-card-icon">
      <component :is="icon" :size="32" />
    </div>
    
    <div class="flow-card-content">
      <h3>{{ title }}</h3>
      <p>{{ description }}</p>
    </div>
    
    <div class="flow-card-price" v-if="price">
      <span>{{ price }}€</span>
    </div>
    
    <div class="flow-card-badge" v-if="badge">
      {{ badge }}
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  title: {
    type: String,
    required: true
  },
  description: {
    type: String,
    required: true
  },
  icon: {
    type: [String, Object],
    required: true
  },
  price: {
    type: Number,
    default: null
  },
  badge: {
    type: String,
    default: null
  },
  isSelected: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['select']);

const selectCard = () => {
  emit('select', {
    title: props.title,
    description: props.description,
    price: props.price,
    badge: props.badge
  });
};
</script>

<style scoped>
.flow-card {
  background: white;
  border: 3px solid var(--miwa-gray-100);
  border-radius: 15px;
  padding: 25px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.flow-card:hover {
  border-color: var(--miwa-turquoise);
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 179, 164, 0.15);
}

.flow-card.selected {
  border-color: var(--miwa-turquoise);
  background: linear-gradient(135deg, rgba(0, 179, 164, 0.05), rgba(0, 179, 164, 0.02));
  border-width: 4px;
  transform: scale(1.02);
}

.flow-card-icon {
  width: 60px;
  height: 60px;
  background: var(--miwa-gray-50);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
  color: var(--miwa-turquoise);
}

.flow-card.selected .flow-card-icon {
  background: var(--miwa-turquoise);
  color: white;
}

.flow-card-content h3 {
  color: var(--miwa-text-dark);
  margin: 0 0 10px 0;
  font-size: 1.2rem;
  font-weight: 600;
}

.flow-card-content p {
  color: var(--miwa-text-muted);
  margin: 0;
  line-height: 1.5;
  font-size: 0.95rem;
}

.flow-card-price {
  margin-top: 15px;
  font-size: 1.5rem;
  font-weight: 800;
  color: var(--miwa-turquoise);
}

.flow-card-badge {
  position: absolute;
  top: 15px;
  right: 15px;
  background: var(--miwa-violet);
  color: white;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
}

@media (max-width: 768px) {
  .flow-card {
    padding: 20px;
  }
  
  .flow-card-icon {
    width: 50px;
    height: 50px;
    margin-bottom: 15px;
  }
  
  .flow-card-content h3 {
    font-size: 1.1rem;
  }
}
</style>
