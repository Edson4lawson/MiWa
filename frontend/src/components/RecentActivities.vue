<template>
  <div class="flow-root">
    <ul class="-mb-8">
      <li v-for="(activity, index) in activities" :key="index" class="relative pb-8">
        <div class="relative flex items-start space-x-3">
          <div class="relative">
            <span class="h-8 w-8 rounded-full flex items-center justify-center ring-8 ring-white" :class="iconBgClass">
              {{ activityIcon }}
            </span>
          </div>
          <div class="min-w-0 flex-1">
            <div class="text-sm text-gray-900">
              {{ activity.message }}
            </div>
            <p class="mt-0.5 text-xs text-gray-500">
              {{ activity.time }}
            </p>
          </div>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  activities: {
    type: Array,
    required: true
  }
})

const activityIcon = computed(() => {
  const icons = {
    reservation: '📅',
    itinerary: '🤖',
    partner: '🤝',
    review: '⭐'
  }
  return icons[props.activities[0]?.type] || '📝'
})

const iconBgClass = computed(() => {
  const colors = {
    reservation: 'bg-blue-100',
    itinerary: 'bg-purple-100',
    partner: 'bg-green-100',
    review: 'bg-yellow-100'
  }
  return colors[props.activities[0]?.type] || 'bg-gray-100'
})
</script>
