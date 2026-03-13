<template>
  <div class="globe-three">
    <div class="globe-container" ref="globeContainer">
      <canvas ref="canvasElement"></canvas>
      
      <div class="globe-info">
        <div class="info-panel">
          <h3>Destinations Bénin</h3>
          <div class="destination-list">
            <div 
              v-for="dest in destinations" 
              :key="dest.id"
              class="destination-item"
              :class="{ active: selectedDestination === dest.id }"
              @click="selectDestination(dest.id)"
            >
              <div class="destination-marker">{{ dest.marker }}</div>
              <div class="destination-info">
                <span class="destination-name">{{ dest.name }}</span>
                <span class="destination-coords">{{ dest.coords.lat }}, {{ dest.coords.lng }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div class="globe-controls">
        <button @click="zoomIn" class="control-btn">
          <ZoomIn :size="20" />
        </button>
        <button @click="resetView" class="control-btn">
          <RotateCcw :size="20" />
        </button>
        <button @click="zoomOut" class="control-btn">
          <ZoomOut :size="20" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { ZoomIn, ZoomOut, RotateCcw } from 'lucide-vue-next';

const globeContainer = ref(null);
const canvasElement = ref(null);
const selectedDestination = ref(null);

const destinations = [
  { id: 1, name: 'Cotonou', marker: '🏙️', coords: { lat: 6.397, lng: 2.447 } },
  { id: 2, name: 'Ouidah', marker: '🏛️', coords: { lat: 6.363, lng: 2.089 } },
  { id: 3, name: 'Abomey', marker: '👑', coords: { lat: 7.183, lng: 1.991 } },
  { id: 4, name: 'Natitingou', marker: '🏔️', coords: { lat: 10.317, lng: 1.378 } },
  { id: 5, name: 'Porto-Novo', marker: '🏛️', coords: { lat: 6.483, lng: 2.629 } }
];

let scene, camera, renderer, globe, markers = [];

const selectDestination = (id) => {
  selectedDestination.value = id;
  const dest = destinations.find(d => d.id === id);
  if (dest && globe) {
    // Animation vers la destination
    animateToDestination(dest.coords);
  }
};

const zoomIn = () => {
  if (camera) {
    camera.position.z *= 0.9;
  }
};

const zoomOut = () => {
  if (camera) {
    camera.position.z *= 1.1;
  }
};

const resetView = () => {
  if (camera) {
    camera.position.set(0, 0, 300);
    camera.lookAt(0, 0, 0);
  }
};

const animateToDestination = (coords) => {
  // Animation simple vers les coordonnées
  const targetX = (coords.lng / 180) * Math.PI;
  const targetY = (coords.lat / 90) * Math.PI;
  
  // Animation de rotation
  let progress = 0;
  const animate = () => {
    progress += 0.05;
    if (progress <= 1) {
      if (globe) {
        globe.rotation.y = targetX * progress;
        globe.rotation.x = targetY * progress;
      }
      requestAnimationFrame(animate);
    }
  };
  animate();
};

const initGlobe = () => {
  if (!canvasElement.value) return;
  
  // Simulation de globe 3D simple
  const ctx = canvasElement.value.getContext('2d');
  canvasElement.value.width = 400;
  canvasElement.value.height = 400;
  
  const centerX = 200;
  const centerY = 200;
  const radius = 150;
  
  // Dessiner le globe
  const drawGlobe = () => {
    ctx.clearRect(0, 0, 400, 400);
    
    // Cercle principal
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
    ctx.fillStyle = '#1e3c72';
    ctx.fill();
    
    // Gradient pour effet 3D
    const gradient = ctx.createRadialGradient(centerX - 50, centerY - 50, 0, centerX, centerY, radius);
    gradient.addColorStop(0, '#4a90e2');
    gradient.addColorStop(1, '#1e3c72');
    ctx.fillStyle = gradient;
    ctx.fill();
    
    // Marqueurs
    destinations.forEach(dest => {
      const x = centerX + (dest.coords.lng / 180) * radius;
      const y = centerY - (dest.coords.lat / 90) * radius;
      
      ctx.beginPath();
      ctx.arc(x, y, 5, 0, Math.PI * 2);
      ctx.fillStyle = '#ff6b6b';
      ctx.fill();
      ctx.strokeStyle = 'white';
      ctx.lineWidth = 2;
      ctx.stroke();
    });
  };
  
  drawGlobe();
};

onMounted(() => {
  initGlobe();
});

onUnmounted(() => {
  // Nettoyage Three.js si nécessaire
});
</script>

<style scoped>
.globe-three {
  width: 100%;
  height: 500px;
  background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
  border-radius: 20px;
  overflow: hidden;
  position: relative;
}

.globe-container {
  width: 100%;
  height: 100%;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

canvas {
  border-radius: 50%;
  box-shadow: 0 0 50px rgba(0, 0, 0, 0.5);
}

.globe-info {
  position: absolute;
  top: 20px;
  left: 20px;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(10px);
  border-radius: 15px;
  padding: 20px;
  color: white;
  max-width: 250px;
}

.info-panel h3 {
  margin: 0 0 15px 0;
  font-size: 1.2rem;
  color: var(--miwa-turquoise);
}

.destination-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.destination-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.3s ease;
}

.destination-item:hover,
.destination-item.active {
  background: rgba(0, 179, 164, 0.2);
}

.destination-marker {
  font-size: 1.2rem;
}

.destination-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.destination-name {
  font-weight: 600;
  font-size: 0.9rem;
}

.destination-coords {
  font-size: 0.8rem;
  opacity: 0.7;
}

.globe-controls {
  position: absolute;
  bottom: 20px;
  right: 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: rgba(0, 0, 0, 0.8);
  backdrop-filter: blur(10px);
  padding: 10px;
  border-radius: 15px;
}

.control-btn {
  background: rgba(255, 255, 255, 0.1);
  border: none;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: white;
  transition: all 0.3s ease;
}

.control-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  transform: scale(1.1);
}

@media (max-width: 768px) {
  .globe-three {
    height: 400px;
  }
  
  .globe-info {
    top: 10px;
    left: 10px;
    padding: 15px;
    max-width: 200px;
  }
  
  .globe-controls {
    bottom: 10px;
    right: 10px;
  }
  
  .control-btn {
    width: 35px;
    height: 35px;
  }
}
</style>
