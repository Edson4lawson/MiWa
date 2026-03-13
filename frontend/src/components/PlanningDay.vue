<template>
  <div class="planning-day">
    <div class="day-header">
      <div class="day-info">
        <h2>{{ day.title }}</h2>
        <span class="day-date">{{ day.date }}</span>
      </div>
      <div class="day-summary">
        <div class="summary-item">
          <span class="summary-label">Activités:</span>
          <span class="summary-value">{{ day.activities.length }}</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">Budget:</span>
          <span class="summary-value">{{ dayTotal }}€</span>
        </div>
      </div>
    </div>
    
    <div class="day-timeline">
      <div class="timeline-line"></div>
      <div 
        v-for="activity in day.activities" 
        :key="activity.id"
        class="timeline-item"
      >
        <div class="timeline-marker">
          <div class="marker-dot"></div>
          <div class="marker-time">{{ activity.time }}</div>
        </div>
        
        <div class="activity-card">
          <div class="activity-header">
            <h3>{{ activity.title }}</h3>
            <div class="activity-duration">
              <Clock :size="16" />
              <span>{{ activity.duration }}</span>
            </div>
          </div>
          
          <p class="activity-description">{{ activity.description }}</p>
          
          <div class="activity-details">
            <div class="detail-item">
              <MapPin :size="14" />
              <span>{{ activity.location }}</span>
            </div>
            <div class="detail-item" v-if="activity.price">
              <span class="price">{{ activity.price }}€</span>
            </div>
          </div>
          
          <div class="activity-tags">
            <span 
              v-for="tag in activity.tags" 
              :key="tag"
              class="activity-tag"
            >
              {{ tag }}
            </span>
          </div>
          
          <div class="premium-badge" v-if="activity.isPremium">
            <Star :size="16" />
            <span>Premium</span>
          </div>
        </div>
      </div>
    </div>
    
    <div class="day-actions">
      <button @click="editDay" class="btn-secondary">
        <Edit3 :size="16" />
        <span>Modifier</span>
      </button>
      <button @click="duplicateDay" class="btn-secondary">
        <Copy :size="16" />
        <span>Dupliquer</span>
      </button>
      <button @click="deleteDay" class="btn-danger">
        <Trash2 :size="16" />
        <span>Supprimer</span>
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { Clock, MapPin, Star, Edit3, Copy, Trash2 } from 'lucide-vue-next';

const props = defineProps({
  day: {
    type: Object,
    required: true
  }
});

const emit = defineEmits(['edit', 'duplicate', 'delete']);

const dayTotal = computed(() => {
  return props.day.activities.reduce((total, activity) => {
    return total + (activity.price || 0);
  }, 0);
});

const editDay = () => {
  emit('edit', props.day);
};

const duplicateDay = () => {
  emit('duplicate', props.day);
};

const deleteDay = () => {
  emit('delete', props.day);
};
</script>

<style scoped>
.planning-day {
  background: white;
  border-radius: 20px;
  padding: 30px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  margin-bottom: 25px;
}

.day-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 2px solid var(--miwa-gray-100);
}

.day-info h2 {
  color: var(--miwa-turquoise);
  margin: 0 0 5px 0;
  font-size: 1.5rem;
}

.day-date {
  color: var(--miwa-text-muted);
  font-size: 0.9rem;
}

.day-summary {
  display: flex;
  gap: 20px;
}

.summary-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.summary-label {
  font-size: 0.8rem;
  color: var(--miwa-text-muted);
  text-transform: uppercase;
}

.summary-value {
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--miwa-turquoise);
}

.day-timeline {
  position: relative;
  margin-bottom: 25px;
}

.timeline-line {
  position: absolute;
  left: 20px;
  top: 0;
  bottom: 0;
  width: 2px;
  background: var(--miwa-gray-200);
}

.timeline-item {
  display: flex;
  gap: 25px;
  margin-bottom: 30px;
  position: relative;
}

.timeline-marker {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  z-index: 2;
}

.marker-dot {
  width: 12px;
  height: 12px;
  background: var(--miwa-turquoise);
  border-radius: 50%;
  border: 3px solid white;
  box-shadow: 0 2px 8px rgba(0, 179, 164, 0.3);
}

.marker-time {
  margin-top: 8px;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--miwa-turquoise);
  background: var(--miwa-gray-50);
  padding: 4px 8px;
  border-radius: 10px;
}

.activity-card {
  flex: 1;
  background: var(--miwa-gray-50);
  border-radius: 15px;
  padding: 20px;
  position: relative;
  border-left: 3px solid var(--miwa-gray-200);
}

.activity-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 15px;
}

.activity-header h3 {
  color: var(--miwa-text-dark);
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
}

.activity-duration {
  display: flex;
  align-items: center;
  gap: 5px;
  color: var(--miwa-text-muted);
  font-size: 0.9rem;
}

.activity-description {
  color: var(--miwa-text-muted);
  margin: 0 0 15px 0;
  line-height: 1.5;
}

.activity-details {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
  margin-bottom: 15px;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 0.9rem;
  color: var(--miwa-text-muted);
}

.price {
  color: var(--miwa-turquoise);
  font-weight: 600;
}

.activity-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 15px;
}

.activity-tag {
  background: var(--miwa-violet-subtle);
  color: var(--miwa-violet);
  padding: 4px 10px;
  border-radius: 15px;
  font-size: 0.8rem;
  font-weight: 500;
}

.premium-badge {
  position: absolute;
  top: 15px;
  right: 15px;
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

.day-actions {
  display: flex;
  gap: 10px;
  justify-content: flex-end;
}

.btn-secondary,
.btn-danger {
  display: flex;
  align-items: center;
  gap: 5px;
  padding: 10px 15px;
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

.btn-danger {
  background: #ef4444;
  color: white;
  border: none;
}

.btn-secondary:hover {
  background: var(--miwa-turquoise);
  color: white;
}

.btn-danger:hover {
  background: #dc2626;
}

@media (max-width: 768px) {
  .planning-day {
    padding: 20px;
  }
  
  .day-header {
    flex-direction: column;
    gap: 15px;
  }
  
  .timeline-item {
    flex-direction: column;
    gap: 15px;
  }
  
  .timeline-marker {
    align-self: flex-start;
  }
  
  .day-actions {
    flex-wrap: wrap;
  }
}
</style>
