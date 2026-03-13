<template>
  <div class="planning-board">
    <div class="board-container">
      <div v-for="day in tripData.days" :key="day.day" class="day-section">
        <div class="day-header">
          <h3>{{ day.title }}</h3>
        </div>
        
        <div class="activities-timeline">
          <div 
            v-for="activity in day.activities" 
            :key="activity.id"
            class="activity-card"
            :class="{ premium: activity.isPremium }"
          >
            <div class="activity-time">{{ activity.time }}</div>
            <div class="activity-content">
              <h4>{{ activity.title }}</h4>
              <p>{{ activity.description }}</p>
              <div class="activity-meta">
                <span class="activity-type">{{ activity.type }}</span>
                <span class="activity-rating" v-if="activity.rating">
                  ⭐ {{ activity.rating }}
                </span>
              </div>
            </div>
            <div class="premium-badge" v-if="activity.isPremium">
              ⭐ Premium
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue';

const props = defineProps({
  tripData: {
    type: Object,
    required: true
  }
});

const emit = defineEmits(['update-trip']);
</script>

<style scoped>
.planning-board {
  max-width: 1200px;
  margin: 0 auto;
}

.board-container {
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.day-section {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 20px;
  padding: 30px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.day-header {
  margin-bottom: 25px;
  padding-bottom: 15px;
  border-bottom: 2px solid var(--miwa-turquoise);
}

.day-header h3 {
  color: var(--miwa-turquoise);
  font-size: 1.5rem;
  margin: 0;
}

.activities-timeline {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.activity-card {
  display: flex;
  gap: 20px;
  padding: 20px;
  background: white;
  border-radius: 15px;
  border-left: 4px solid var(--miwa-gray-200);
  transition: all 0.3s ease;
  position: relative;
}

.activity-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
}

.activity-card.premium {
  border-left-color: var(--miwa-turquoise);
  background: linear-gradient(135deg, rgba(0, 179, 164, 0.05), white);
}

.activity-time {
  min-width: 80px;
  font-weight: 600;
  color: var(--miwa-turquoise);
  font-size: 0.9rem;
}

.activity-content {
  flex: 1;
}

.activity-content h4 {
  margin: 0 0 10px 0;
  color: var(--miwa-text-dark);
  font-size: 1.1rem;
}

.activity-content p {
  margin: 0 0 15px 0;
  color: var(--miwa-text-muted);
  line-height: 1.5;
}

.activity-meta {
  display: flex;
  gap: 15px;
  align-items: center;
}

.activity-type {
  background: var(--miwa-gray-100);
  color: var(--miwa-text-muted);
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
  text-transform: uppercase;
}

.activity-rating {
  color: var(--miwa-turquoise);
  font-size: 0.9rem;
  font-weight: 500;
}

.premium-badge {
  position: absolute;
  top: 15px;
  right: 15px;
  background: var(--miwa-turquoise);
  color: white;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
}

@media (max-width: 480px) {
  .day-section {
    padding: 20px 15px;
    margin-bottom: 15px;
  }
  
  .day-header {
    margin-bottom: 15px;
    padding-bottom: 10px;
  }
  
  .day-header h3 {
    font-size: 1.2rem;
  }
  
  .activities-timeline {
    gap: 15px;
  }
  
  .activity-card {
    flex-direction: column;
    gap: 12px;
    padding: 15px;
  }
  
  .activity-time {
    min-width: auto;
    font-size: 0.8rem;
  }
  
  .activity-content h4 {
    font-size: 1rem;
  }
  
  .activity-content p {
    font-size: 0.85rem;
    margin-bottom: 10px;
  }
  
  .activity-meta {
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
  }
  
  .premium-badge {
    position: static;
    align-self: flex-start;
    margin-top: 10px;
  }
}

@media (min-width: 481px) and (max-width: 768px) {
  .day-section {
    padding: 25px 20px;
    margin-bottom: 20px;
  }
  
  .day-header {
    margin-bottom: 20px;
    padding-bottom: 12px;
  }
  
  .day-header h3 {
    font-size: 1.3rem;
  }
  
  .activities-timeline {
    gap: 18px;
  }
  
  .activity-card {
    gap: 15px;
    padding: 18px;
  }
  
  .activity-time {
    min-width: 70px;
    font-size: 0.85rem;
  }
  
  .activity-content h4 {
    font-size: 1.05rem;
  }
  
  .activity-content p {
    font-size: 0.9rem;
    margin-bottom: 12px;
  }
  
  .activity-meta {
    gap: 10px;
  }
  
  .premium-badge {
    position: static;
    align-self: flex-start;
    margin-top: 12px;
  }
}

@media (min-width: 769px) and (max-width: 1024px) {
  .day-section {
    padding: 28px 25px;
    margin-bottom: 25px;
  }
  
  .day-header {
    margin-bottom: 22px;
    padding-bottom: 15px;
  }
  
  .day-header h3 {
    font-size: 1.4rem;
  }
  
  .activities-timeline {
    gap: 20px;
  }
  
  .activity-card {
    gap: 18px;
    padding: 20px;
  }
  
  .activity-time {
    min-width: 75px;
    font-size: 0.9rem;
  }
  
  .activity-content h4 {
    font-size: 1.1rem;
  }
  
  .activity-content p {
    font-size: 0.95rem;
    margin-bottom: 15px;
  }
  
  .activity-meta {
    gap: 12px;
  }
  
  .premium-badge {
    position: absolute;
    top: 15px;
    right: 15px;
  }
}

@media (min-width: 1025px) {
  .day-section {
    padding: 30px;
    margin-bottom: 40px;
  }
  
  .day-header {
    margin-bottom: 25px;
    padding-bottom: 15px;
  }
  
  .day-header h3 {
    font-size: 1.5rem;
  }
  
  .activities-timeline {
    gap: 20px;
  }
  
  .activity-card {
    gap: 20px;
    padding: 20px;
  }
  
  .activity-time {
    min-width: 80px;
    font-size: 0.9rem;
  }
  
  .activity-content h4 {
    font-size: 1.1rem;
  }
  
  .activity-content p {
    font-size: 1rem;
    margin-bottom: 15px;
  }
  
  .activity-meta {
    gap: 15px;
  }
  
  .premium-badge {
    position: absolute;
    top: 15px;
    right: 15px;
  }
}
</style>
