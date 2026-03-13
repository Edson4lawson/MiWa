<template>
  <div class="day-column">
    <div class="day-header">
      <h3>{{ day.title }}</h3>
      <span class="day-date">{{ day.date }}</span>
    </div>
    
    <div class="day-activities">
      <div 
        v-for="activity in day.activities" 
        :key="activity.id"
        class="activity-item"
        :class="{ premium: activity.isPremium }"
      >
        <div class="activity-time">
          <Clock :size="16" />
          <span>{{ activity.time }}</span>
        </div>
        
        <div class="activity-content">
          <h4>{{ activity.title }}</h4>
          <p>{{ activity.description }}</p>
          <div class="activity-meta">
            <span class="activity-duration">{{ activity.duration }}</span>
            <span class="activity-price">{{ activity.price }}€</span>
          </div>
        </div>
        
        <div class="premium-badge" v-if="activity.isPremium">
          <Star :size="16" />
          <span>Premium</span>
        </div>
      </div>
    </div>
    
    <div class="day-summary">
      <div class="summary-item">
        <span>Total journée:</span>
        <span class="total-price">{{ dayTotal }}€</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { Clock, Star } from 'lucide-vue-next';

const props = defineProps({
  day: {
    type: Object,
    required: true
  }
});

const dayTotal = computed(() => {
  return props.day.activities.reduce((total, activity) => {
    return total + (activity.price || 0);
  }, 0);
});
</script>

<style scoped>
.day-column {
  background: white;
  border-radius: 20px;
  padding: 25px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

.day-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  padding-bottom: 15px;
  border-bottom: 2px solid var(--miwa-gray-100);
}

.day-header h3 {
  color: var(--miwa-turquoise);
  margin: 0;
  font-size: 1.3rem;
}

.day-date {
  color: var(--miwa-text-muted);
  font-size: 0.9rem;
}

.day-activities {
  margin-bottom: 20px;
}

.activity-item {
  display: flex;
  gap: 15px;
  padding: 15px;
  border-left: 3px solid var(--miwa-gray-100);
  border-radius: 0 10px 10px 0;
  margin-bottom: 15px;
  position: relative;
}

.activity-item.premium {
  border-left-color: var(--miwa-turquoise);
  background: linear-gradient(90deg, rgba(0, 179, 164, 0.05), transparent);
}

.activity-time {
  display: flex;
  align-items: center;
  gap: 5px;
  min-width: 80px;
  color: var(--miwa-turquoise);
  font-weight: 600;
  font-size: 0.9rem;
}

.activity-content {
  flex: 1;
}

.activity-content h4 {
  color: var(--miwa-text-dark);
  margin: 0 0 8px 0;
  font-size: 1.1rem;
}

.activity-content p {
  color: var(--miwa-text-muted);
  margin: 0 0 10px 0;
  line-height: 1.4;
  font-size: 0.9rem;
}

.activity-meta {
  display: flex;
  gap: 15px;
  font-size: 0.85rem;
}

.activity-duration {
  color: var(--miwa-text-muted);
}

.activity-price {
  color: var(--miwa-turquoise);
  font-weight: 600;
}

.premium-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  display: flex;
  align-items: center;
  gap: 5px;
  background: var(--miwa-turquoise);
  color: white;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
}

.day-summary {
  background: var(--miwa-gray-50);
  padding: 15px;
  border-radius: 10px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.summary-item {
  font-weight: 600;
}

.total-price {
  color: var(--miwa-turquoise);
  font-size: 1.2rem;
}

@media (max-width: 768px) {
  .day-column {
    padding: 20px;
  }
  
  .activity-item {
    flex-direction: column;
    gap: 10px;
  }
  
  .activity-time {
    min-width: auto;
  }
  
  .premium-badge {
    position: static;
    align-self: flex-start;
    margin-bottom: 10px;
  }
}
</style>
