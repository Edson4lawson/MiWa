<template>
  <div class="text-center">
    <div class="relative inline-flex items-center justify-center">
      <svg class="w-32 h-32">
        <circle
          class="text-gray-200"
          stroke="currentColor"
          stroke-width="10"
          fill="transparent"
          r="58"
          cx="64"
          cy="64"
        />
        <circle
          class="text-green-500"
          stroke="currentColor"
          stroke-width="10"
          fill="transparent"
          r="58"
          cx="64"
          cy="64"
          :stroke-dasharray="circumference"
          :stroke-dashoffset="dashOffset"
          transform="rotate(-90 64 64)"
          style="transition: all 0.5s ease-out"
        />
      </svg>
      <div class="absolute">
        <span class="text-3xl font-bold text-gray-900">{{ value }}</span>
      </div>
    </div>
    <p class="mt-2 text-sm text-gray-600">Note moyenne</p>
    <div class="flex justify-center mt-1">
      <span v-for="i in 5" :key="i" class="text-yellow-400">
        {{ i <= Math.round(value) ? '⭐' : '☆' }}
      </span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  value: {
    type: Number,
    default: 4.5
  }
})

const circumference = computed(() => 2 * Math.PI * 58)
const dashOffset = computed(() => {
  const percentage = (props.value / 5) * 100
  return circumference.value - (percentage / 100) * circumference.value
})
</script>
