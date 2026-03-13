<template>
  <div class="swiper-container">
    <div class="swiper-wrapper" ref="swiperWrapper">
      <div 
        v-for="(slide, index) in slides" 
        :key="index"
        class="swiper-slide"
        :class="{ active: currentSlide === index }"
      >
        <img :src="slide.image" :alt="slide.title" />
        <div class="slide-content">
          <h3>{{ slide.title }}</h3>
          <p>{{ slide.description }}</p>
        </div>
      </div>
    </div>
    
    <button 
      @click="previousSlide" 
      class="swiper-button swiper-button-prev"
      :disabled="currentSlide === 0"
    >
      <ChevronLeft :size="24" />
    </button>
    
    <button 
      @click="nextSlide" 
      class="swiper-button swiper-button-next"
      :disabled="currentSlide === slides.length - 1"
    >
      <ChevronRight :size="24" />
    </button>
    
    <div class="swiper-pagination">
      <div 
        v-for="(slide, index) in slides" 
        :key="index"
        class="pagination-dot"
        :class="{ active: currentSlide === index }"
        @click="goToSlide(index)"
      ></div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { ChevronLeft, ChevronRight } from 'lucide-vue-next';

const props = defineProps({
  slides: {
    type: Array,
    required: true
  },
  autoplay: {
    type: Boolean,
    default: false
  },
  interval: {
    type: Number,
    default: 5000
  }
});

const currentSlide = ref(0);
const swiperWrapper = ref(null);
let autoplayInterval = null;

const previousSlide = () => {
  if (currentSlide.value > 0) {
    currentSlide.value--;
    updateSliderPosition();
  }
};

const nextSlide = () => {
  if (currentSlide.value < props.slides.length - 1) {
    currentSlide.value++;
    updateSliderPosition();
  }
};

const goToSlide = (index) => {
  currentSlide.value = index;
  updateSliderPosition();
};

const updateSliderPosition = () => {
  if (swiperWrapper.value) {
    const offset = -currentSlide.value * 100;
    swiperWrapper.value.style.transform = `translateX(${offset}%)`;
  }
};

const startAutoplay = () => {
  if (props.autoplay) {
    autoplayInterval = setInterval(() => {
      if (currentSlide.value < props.slides.length - 1) {
        nextSlide();
      } else {
        currentSlide.value = 0;
        updateSliderPosition();
      }
    }, props.interval);
  }
};

const stopAutoplay = () => {
  if (autoplayInterval) {
    clearInterval(autoplayInterval);
  }
};

onMounted(() => {
  updateSliderPosition();
  startAutoplay();
});

onUnmounted(() => {
  stopAutoplay();
});
</script>

<style scoped>
.swiper-container {
  position: relative;
  width: 100%;
  overflow: hidden;
  border-radius: 15px;
}

.swiper-wrapper {
  display: flex;
  transition: transform 0.5s ease-in-out;
}

.swiper-slide {
  min-width: 100%;
  position: relative;
}

.swiper-slide img {
  width: 100%;
  height: 400px;
  object-fit: cover;
}

.slide-content {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.8));
  color: white;
  padding: 30px;
}

.slide-content h3 {
  margin: 0 0 10px 0;
  font-size: 1.5rem;
}

.slide-content p {
  margin: 0;
  font-size: 1rem;
  opacity: 0.9;
}

.swiper-button {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(255, 255, 255, 0.9);
  border: none;
  border-radius: 50%;
  width: 50px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  z-index: 10;
}

.swiper-button:hover:not(:disabled) {
  background: white;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

.swiper-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.swiper-button-prev {
  left: 20px;
}

.swiper-button-next {
  right: 20px;
}

.swiper-pagination {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 10px;
  z-index: 10;
}

.pagination-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.5);
  cursor: pointer;
  transition: all 0.3s ease;
}

.pagination-dot.active {
  background: white;
  transform: scale(1.2);
}

@media (max-width: 768px) {
  .swiper-slide img {
    height: 250px;
  }
  
  .swiper-button {
    width: 40px;
    height: 40px;
  }
  
  .swiper-button-prev {
    left: 10px;
  }
  
  .swiper-button-next {
    right: 10px;
  }
  
  .slide-content {
    padding: 20px;
  }
}
</style>
