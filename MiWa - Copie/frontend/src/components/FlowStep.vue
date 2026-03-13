<template>
  <div class="flow-step" :class="{ active: isActive, completed: isCompleted }">
    <div class="step-indicator">
      <div class="step-number">{{ stepNumber }}</div>
      <div class="step-line" v-if="!isLast"></div>
    </div>
    
    <div class="step-content">
      <h3>{{ title }}</h3>
      <p v-if="description">{{ description }}</p>
      
      <div class="step-options" v-if="options && options.length > 0">
        <FlowOption
          v-for="option in options"
          :key="option.value"
          :label="option.label"
          :description="option.description"
          :icon="option.icon"
          :price="option.price"
          :badge="option.badge"
          :is-selected="selectedValue === option.value"
          :disabled="disabled"
          @select="selectOption(option.value)"
        />
      </div>
      
      <div class="step-custom" v-else>
        <slot></slot>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import FlowOption from './FlowOption.vue';

const props = defineProps({
  stepNumber: {
    type: Number,
    required: true
  },
  title: {
    type: String,
    required: true
  },
  description: {
    type: String,
    default: ''
  },
  options: {
    type: Array,
    default: () => []
  },
  selectedValue: {
    type: [String, Number],
    default: null
  },
  isActive: {
    type: Boolean,
    default: false
  },
  isCompleted: {
    type: Boolean,
    default: false
  },
  isLast: {
    type: Boolean,
    default: false
  },
  disabled: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['select']);

const selectOption = (value) => {
  if (!props.disabled) {
    emit('select', value);
  }
};
</script>

<style scoped>
.flow-step {
  display: flex;
  gap: 30px;
  margin-bottom: 40px;
  opacity: 0.6;
  transition: opacity 0.3s ease;
}

.flow-step.active {
  opacity: 1;
}

.flow-step.completed {
  opacity: 0.8;
}

.step-indicator {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}

.step-number {
  width: 50px;
  height: 50px;
  background: var(--miwa-gray-100);
  color: var(--miwa-text-muted);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1.2rem;
  transition: all 0.3s ease;
}

.flow-step.active .step-number {
  background: var(--miwa-turquoise);
  color: white;
  transform: scale(1.1);
}

.flow-step.completed .step-number {
  background: var(--miwa-turquoise);
  color: white;
}

.step-line {
  width: 2px;
  height: 60px;
  background: var(--miwa-gray-100);
  margin-top: 10px;
}

.flow-step.completed .step-line {
  background: var(--miwa-turquoise);
}

.step-content {
  flex: 1;
  padding-top: 5px;
}

.step-content h3 {
  color: var(--miwa-text-dark);
  margin: 0 0 10px 0;
  font-size: 1.3rem;
  font-weight: 600;
}

.step-content p {
  color: var(--miwa-text-muted);
  margin: 0 0 20px 0;
  line-height: 1.5;
}

.step-options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
}

.step-custom {
  background: white;
  border: 2px solid var(--miwa-gray-100);
  border-radius: 15px;
  padding: 20px;
}

@media (max-width: 768px) {
  .flow-step {
    flex-direction: column;
    gap: 20px;
  }
  
  .step-indicator {
    flex-direction: row;
    width: 100%;
    justify-content: flex-start;
  }
  
  .step-line {
    width: 60px;
    height: 2px;
    margin: 0 0 0 10px;
  }
  
  .step-options {
    grid-template-columns: 1fr;
  }
}
</style>
