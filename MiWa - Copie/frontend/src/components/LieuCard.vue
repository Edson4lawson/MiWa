<template>
  <div class="lieu-card" :class="{ premium: isPremium, selected: isSelected }">
    <div class="lieu-image">
      <img :src="lieu.image" :alt="lieu.name" />
      <div class="lieu-category" v-if="lieu.category">
        {{ lieu.category }}
      </div>
    </div>
    
    <div class="lieu-content">
      <h3>{{ lieu.name }}</h3>
      <p class="lieu-description">{{ lieu.description }}</p>
      
      <div class="lieu-meta">
        <div class="lieu-location">
          <MapPin :size="16" />
          <span>{{ lieu.location }}</span>
        </div>
        <div class="lieu-rating" v-if="lieu.rating">
          <Star :size="16" />
          <span>{{ lieu.rating }}/5</span>
        </div>
      </div>
      
      <div class="lieu-features">
        <span 
          v-for="feature in lieu.features" 
          :key="feature"
          class="feature-tag"
        >
          {{ feature }}
        </span>
      </div>
      
      <div class="lieu-price" v-if="lieu.price">
        <span class="price-amount">{{ lieu.price }}€</span>
        <span class="price-period">/personne</span>
      </div>
      
      <button @click="selectLieu" class="btn-select">
        {{ isSelected ? 'Sélectionné' : 'Sélectionner' }}
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { MapPin, Star } from 'lucide-vue-next';

const props = defineProps({
  lieu: {
    type: Object,
    required: true
  },
  isSelected: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['select']);

const isPremium = computed(() => {
  return props.lieu.price > 150 || props.lieu.category === 'Luxe';
});

const selectLieu = () => {
  emit('select', props.lieu);
};
</script>

<style scoped>
.lieu-card {
  background: white;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
}

.lieu-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15);
}

.lieu-card.selected {
  border: 3px solid var(--miwa-turquoise);
  transform: scale(1.02);
}

.lieu-card.premium {
  border: 2px solid var(--miwa-turquoise);
}

.lieu-image {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.lieu-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.lieu-card:hover .lieu-image img {
  transform: scale(1.05);
}

.lieu-category {
  position: absolute;
  top: 15px;
  left: 15px;
  background: var(--miwa-turquoise);
  color: white;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
}

.lieu-content {
  padding: 25px;
}

.lieu-content h3 {
  color: var(--miwa-text-dark);
  margin: 0 0 10px 0;
  font-size: 1.3rem;
  font-weight: 600;
}

.lieu-description {
  color: var(--miwa-text-muted);
  margin: 0 0 15px 0;
  line-height: 1.5;
  font-size: 0.95rem;
}

.lieu-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.lieu-location,
.lieu-rating {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 0.9rem;
  color: var(--miwa-text-muted);
}

.lieu-rating {
  color: var(--miwa-turquoise);
  font-weight: 600;
}

.lieu-features {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 20px;
}

.feature-tag {
  background: var(--miwa-gray-50);
  color: var(--miwa-text-muted);
  padding: 4px 10px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.lieu-price {
  display: flex;
  align-items: baseline;
  gap: 5px;
  margin-bottom: 20px;
}

.price-amount {
  font-size: 1.5rem;
  font-weight: 800;
  color: var(--miwa-turquoise);
}

.price-period {
  font-size: 0.9rem;
  color: var(--miwa-text-muted);
}

.btn-select {
  width: 100%;
  padding: 12px;
  background: var(--miwa-turquoise);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-select:hover {
  background: var(--miwa-turquoise-dark);
}

@media (max-width: 768px) {
  .lieu-image {
    height: 150px;
  }
  
  .lieu-content {
    padding: 20px;
  }
  
  .lieu-meta {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .lieu-features {
    gap: 5px;
  }
}
</style>
