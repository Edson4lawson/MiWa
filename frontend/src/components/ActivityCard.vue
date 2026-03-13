<template>
  <div class="activity-card" :class="{ premium: isPremium }">
    <div class="activity-image">
      <img :src="activity.image" :alt="activity.title" />
      <div class="activity-badge" v-if="activity.category">
        {{ activity.category }}
      </div>
    </div>
    
    <div class="activity-content">
      <h3>{{ activity.title }}</h3>
      <p class="activity-description">{{ activity.description }}</p>
      
      <div class="activity-meta">
        <div class="activity-duration">
          <Clock :size="16" />
          <span>{{ activity.duration }}</span>
        </div>
        <div class="activity-price">
          <span>{{ activity.price }}€</span>
        </div>
      </div>
      
      <div class="activity-rating" v-if="activity.rating">
        <Star :size="16" />
        <span>{{ activity.rating }}/5</span>
      </div>
      
      <button @click="selectActivity" class="btn-select">
        {{ isSelected ? 'Sélectionné' : 'Sélectionner' }}
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { Clock, Star } from 'lucide-vue-next';

const props = defineProps({
  activity: {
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
  return props.activity.price > 100 || props.activity.category === 'Luxe';
});

const selectActivity = () => {
  emit('select', props.activity);
};
</script>

<style scoped>
.activity-card {
  background: white;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  cursor: pointer;
}

.activity-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15);
}

.activity-card.premium {
  border: 2px solid var(--miwa-turquoise);
}

.activity-image {
  position: relative;
  height: 180px;
  overflow: hidden;
}

.activity-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.activity-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: var(--miwa-turquoise);
  color: white;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
}

.activity-content {
  padding: 20px;
}

.activity-content h3 {
  color: var(--miwa-text-dark);
  margin: 0 0 10px 0;
  font-size: 1.2rem;
}

.activity-description {
  color: var(--miwa-text-muted);
  margin: 0 0 15px 0;
  line-height: 1.5;
  font-size: 0.9rem;
}

.activity-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.activity-duration,
.activity-price {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 0.9rem;
  color: var(--miwa-text-muted);
}

.activity-price {
  font-weight: 700;
  color: var(--miwa-turquoise);
}

.activity-rating {
  display: flex;
  align-items: center;
  gap: 5px;
  margin-bottom: 15px;
  font-size: 0.9rem;
  color: var(--miwa-turquoise);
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
  .activity-image {
    height: 150px;
  }
  
  .activity-content {
    padding: 15px;
  }
}
</style>
