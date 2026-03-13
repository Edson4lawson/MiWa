<template>
  <div class="flow-option" :class="{ selected: isSelected, disabled: disabled }">
    <div class="option-icon" v-if="icon">
      <component :is="icon" :size="24" />
    </div>
    
    <div class="option-content">
      <h4>{{ label }}</h4>
      <p v-if="description">{{ description }}</p>
    </div>
    
    <div class="option-price" v-if="price">
      <span>{{ price }}€</span>
    </div>
    
    <div class="option-badge" v-if="badge">
      {{ badge }}
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  label: {
    type: String,
    required: true
  },
  description: {
    type: String,
    default: ''
  },
  icon: {
    type: [String, Object],
    default: null
  },
  price: {
    type: Number,
    default: null
  },
  badge: {
    type: String,
    default: null
  },
  isSelected: {
    type: Boolean,
    default: false
  },
  disabled: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['select']);

const selectOption = () => {
  if (!props.disabled) {
    emit('select', {
      label: props.label,
      description: props.description,
      price: props.price,
      badge: props.badge
    });
  }
};
</script>

<style scoped>
.flow-option {
  background: white;
  border: 2px solid var(--miwa-gray-100);
  border-radius: 12px;
  padding: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
  display: flex;
  align-items: flex-start;
  gap: 15px;
}

.flow-option:hover:not(.disabled) {
  border-color: var(--miwa-turquoise);
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 179, 164, 0.12);
}

.flow-option.selected {
  border-color: var(--miwa-turquoise);
  background: rgba(0, 179, 164, 0.08);
  border-width: 3px;
}

.flow-option.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.option-icon {
  width: 40px;
  height: 40px;
  background: var(--miwa-gray-50);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--miwa-turquoise);
  flex-shrink: 0;
}

.flow-option.selected .option-icon {
  background: var(--miwa-turquoise);
  color: white;
}

.option-content {
  flex: 1;
}

.option-content h4 {
  color: var(--miwa-text-dark);
  margin: 0 0 8px 0;
  font-size: 1.1rem;
  font-weight: 600;
}

.option-content p {
  color: var(--miwa-text-muted);
  margin: 0;
  line-height: 1.4;
  font-size: 0.9rem;
}

.option-price {
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--miwa-turquoise);
  margin-left: auto;
  flex-shrink: 0;
}

.option-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: var(--miwa-violet);
  color: white;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.7rem;
  font-weight: 600;
  text-transform: uppercase;
}

@media (max-width: 768px) {
  .flow-option {
    padding: 15px;
    flex-direction: column;
    text-align: center;
  }
  
  .option-icon {
    margin-bottom: 10px;
  }
  
  .option-price {
    margin-left: 0;
    margin-top: 10px;
  }
}
</style>
