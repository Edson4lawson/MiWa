<template>
  <div class="globe-figma">
    <div class="globe-container">
      <div class="globe-3d" ref="globeElement">
        <div class="globe-sphere">
          <div class="globe-marker" 
            v-for="marker in markers" 
            :key="marker.id"
            :style="{ left: marker.x + '%', top: marker.y + '%' }"
          >
            <div class="marker-dot"></div>
            <div class="marker-label">{{ marker.name }}</div>
          </div>
        </div>
      </div>
      
      <div class="globe-controls">
        <button @click="rotateGlobe('left')" class="control-btn">
          <ChevronLeft :size="20" />
        </button>
        <button @click="toggleRotation" class="control-btn">
          <Play v-if="!isRotating" :size="20" />
          <Pause v-else :size="20" />
        </button>
        <button @click="rotateGlobe('right')" class="control-btn">
          <ChevronRight :size="20" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { ChevronLeft, ChevronRight, Play, Pause } from 'lucide-vue-next';

const globeElement = ref(null);
const isRotating = ref(false);
const rotation = ref(0);

const markers = [
  { id: 1, name: 'Cotonou', x: 50, y: 45 },
  { id: 2, name: 'Ouidah', x: 35, y: 50 },
  { id: 3, name: 'Abomey', x: 55, y: 40 },
  { id: 4, name: 'Natitingou', x: 25, y: 35 }
];

let rotationInterval = null;

const rotateGlobe = (direction) => {
  const step = direction === 'left' ? -5 : 5;
  rotation.value += step;
  updateRotation();
};

const toggleRotation = () => {
  isRotating.value = !isRotating.value;
  
  if (isRotating.value) {
    startAutoRotation();
  } else {
    stopAutoRotation();
  }
};

const startAutoRotation = () => {
  rotationInterval = setInterval(() => {
    rotation.value += 1;
    updateRotation();
  }, 50);
};

const stopAutoRotation = () => {
  if (rotationInterval) {
    clearInterval(rotationInterval);
    rotationInterval = null;
  }
};

const updateRotation = () => {
  if (globeElement.value) {
    const sphere = globeElement.value.querySelector('.globe-sphere');
    if (sphere) {
      sphere.style.transform = `rotateY(${rotation.value}deg)`;
    }
  }
};

onMounted(() => {
  // Initialiser le globe
  updateRotation();
});

onUnmounted(() => {
  stopAutoRotation();
});
</script>

<style scoped>
.globe-figma {
  width: 100%;
  height: 500px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  overflow: hidden;
}

.globe-container {
  position: relative;
  width: 300px;
  height: 300px;
}

.globe-3d {
  width: 100%;
  height: 100%;
  perspective: 1000px;
}

.globe-sphere {
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at 30% 30%, #4a90e2, #1e3c72);
  border-radius: 50%;
  position: relative;
  box-shadow: 0 0 50px rgba(0, 0, 0, 0.3);
  transition: transform 0.1s linear;
  transform-style: preserve-3d;
}

.globe-marker {
  position: absolute;
  transform: translateZ(150px);
}

.marker-dot {
  width: 12px;
  height: 12px;
  background: #ff6b6b;
  border-radius: 50%;
  border: 2px solid white;
  box-shadow: 0 0 10px rgba(255, 107, 107, 0.5);
  animation: pulse 2s infinite;
}

.marker-label {
  position: absolute;
  top: -25px;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(0, 0, 0, 0.8);
  color: white;
  padding: 5px 10px;
  border-radius: 15px;
  font-size: 0.8rem;
  white-space: nowrap;
}

.globe-controls {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 10px;
  background: rgba(255, 255, 255, 0.1);
  padding: 10px;
  border-radius: 50px;
  backdrop-filter: blur(10px);
}

.control-btn {
  background: rgba(255, 255, 255, 0.2);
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
  background: rgba(255, 255, 255, 0.3);
  transform: scale(1.1);
}

@keyframes pulse {
  0% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.2);
    opacity: 0.8;
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

@media (max-width: 768px) {
  .globe-figma {
    height: 400px;
  }
  
  .globe-container {
    width: 250px;
    height: 250px;
  }
  
  .globe-controls {
    bottom: 10px;
  }
  
  .control-btn {
    width: 35px;
    height: 35px;
  }
}
</style>
