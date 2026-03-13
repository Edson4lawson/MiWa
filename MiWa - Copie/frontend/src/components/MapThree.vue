<template>
  <div class="map-three">
    <div class="map-placeholder">
      <div class="map-content">
        <div class="map-icon">🗺️</div>
        <h3>Carte Interactive</h3>
        <p>Visualisation de votre parcours au Bénin</p>
        <div class="points-list">
          <div v-for="point in points" :key="point.name" class="point-item">
            <span class="point-name">📍 {{ point.name }}</span>
            <span class="point-gps" v-if="point.gps">{{ point.gps.lat }}, {{ point.gps.lng }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { defineProps } from 'vue';

const props = defineProps({
  points: {
    type: Array,
    default: () => []
  }
});
</script>

<style scoped>
.map-three {
  width: 100%;
  height: 500px;
  border-radius: 20px;
  overflow: hidden;
  position: relative;
}

.map-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.map-content {
  text-align: center;
  color: white;
  padding: 40px;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 20px;
  backdrop-filter: blur(10px);
  max-width: 600px;
}

.map-icon {
  font-size: 4rem;
  margin-bottom: 20px;
}

.map-content h3 {
  margin: 0 0 15px 0;
  font-size: 1.8rem;
  font-weight: 600;
}

.map-content p {
  margin: 0 0 30px 0;
  font-size: 1.1rem;
  opacity: 0.9;
}

.points-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 200px;
  overflow-y: auto;
}

.point-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  backdrop-filter: blur(5px);
}

.point-name {
  font-weight: 500;
  font-size: 0.95rem;
}

.point-gps {
  font-size: 0.8rem;
  opacity: 0.7;
  font-family: monospace;
}

@media (max-width: 480px) {
  .map-three {
    height: 300px;
  }
  
  .map-content {
    padding: 20px;
    margin: 15px;
    max-width: 90%;
  }
  
  .map-icon {
    font-size: 3rem;
    margin-bottom: 15px;
  }
  
  .map-content h3 {
    font-size: 1.4rem;
    margin-bottom: 12px;
  }
  
  .map-content p {
    font-size: 0.9rem;
    margin-bottom: 20px;
  }
  
  .points-list {
    max-height: 120px;
    gap: 10px;
  }
  
  .point-item {
    padding: 10px 12px;
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .point-name {
    font-size: 0.85rem;
  }
  
  .point-gps {
    font-size: 0.75rem;
  }
}

@media (min-width: 481px) and (max-width: 768px) {
  .map-three {
    height: 350px;
  }
  
  .map-content {
    padding: 25px;
    margin: 20px;
    max-width: 95%;
  }
  
  .map-icon {
    font-size: 3.5rem;
    margin-bottom: 18px;
  }
  
  .map-content h3 {
    font-size: 1.6rem;
    margin-bottom: 15px;
  }
  
  .map-content p {
    font-size: 1rem;
    margin-bottom: 25px;
  }
  
  .points-list {
    max-height: 150px;
    gap: 12px;
  }
  
  .point-item {
    padding: 12px 16px;
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
  }
  
  .point-name {
    font-size: 0.9rem;
  }
  
  .point-gps {
    font-size: 0.8rem;
  }
}

@media (min-width: 769px) and (max-width: 1024px) {
  .map-three {
    height: 400px;
  }
  
  .map-content {
    padding: 30px;
    margin: 20px;
    max-width: 600px;
  }
  
  .map-icon {
    font-size: 4rem;
    margin-bottom: 20px;
  }
  
  .map-content h3 {
    font-size: 1.8rem;
    margin-bottom: 15px;
  }
  
  .map-content p {
    font-size: 1.1rem;
    margin-bottom: 30px;
  }
  
  .points-list {
    max-height: 180px;
    gap: 12px;
  }
  
  .point-item {
    padding: 12px 16px;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  }
  
  .point-name {
    font-size: 0.95rem;
  }
  
  .point-gps {
    font-size: 0.8rem;
  }
}

@media (min-width: 1025px) {
  .map-three {
    height: 500px;
  }
  
  .map-content {
    padding: 40px;
    margin: 0 auto;
    max-width: 600px;
  }
  
  .map-icon {
    font-size: 4rem;
    margin-bottom: 20px;
  }
  
  .map-content h3 {
    font-size: 1.8rem;
    margin-bottom: 15px;
  }
  
  .map-content p {
    font-size: 1.1rem;
    margin-bottom: 30px;
  }
  
  .points-list {
    max-height: 200px;
    gap: 12px;
  }
  
  .point-item {
    padding: 12px 16px;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  
  .point-name {
    font-size: 0.95rem;
  }
  
  .point-gps {
    font-size: 0.8rem;
  font-family: monospace;
  }
}
</style>
