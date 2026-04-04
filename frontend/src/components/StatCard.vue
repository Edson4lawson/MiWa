<template>
  <div class="bg-white rounded-lg shadow p-6">
    <div class="flex items-center">
      <div class="flex-shrink-0">
        <div class="w-12 h-12 rounded-full flex items-center justify-center" :class="bgColorClass">
          <span class="text-2xl">{{ icon }}</span>
        </div>
      </div>
      <div class="ml-5 w-0 flex-1">
        <dl>
          <dt class="text-sm font-medium text-gray-500 truncate">
            {{ title }}
          </dt>
          <dd class="flex items-baseline">
            <div class="text-2xl font-semibold text-gray-900">
              {{ value }}
            </div>
            <div
              class="ml-2 flex items-baseline text-sm font-semibold"
              :class="changeColorClass"
            >
              <span>{{ change }}</span>
              <svg class="h-4 w-4" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M5.293 9.707a1 1 0 010-1.414l4-4a1 1 0 011.414 0l4 4a1 1 0 01-1.414 1.414L11 7.414V15a1 1 0 11-2 0V7.414L6.707 9.707a1 1 0 01-1.414 0z" clip-rule="evenodd" />
              </svg>
            </div>
          </dd>
        </dl>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  value: String,
  change: String,
  icon: String,
  color: String
})

const bgColorClass = computed(() => {
  const colors = {
    blue: 'bg-blue-100',
    green: 'bg-green-100',
    purple: 'bg-purple-100',
    yellow: 'bg-yellow-100'
  }
  return colors[props.color] || 'bg-gray-100'
})

const changeColorClass = computed(() => {
  return props.change.startsWith('+') ? 'text-green-600' : 'text-red-600'
})
</script>
const props = defineProps({
  icon: Object,
  label: String,
  value: String,
  evolution: Number,
  lastPeriod: String,
  color: { type: String, default: 'sky' },
  suffix: String
})

const getBgColor = () => {
  const mapping = {
    sky: 'rgba(14, 165, 233, 0.1)',
    emerald: 'rgba(16, 185, 129, 0.1)',
    rose: 'rgba(244, 63, 94, 0.1)',
    amber: 'rgba(245, 158, 11, 0.1)'
  }
  return mapping[props.color] || 'rgba(148, 163, 184, 0.1)'
}
</script>

<style scoped>
/* Force dynamic color classes if needed, though Tailwind 4 handles them well */
.text-sky-500 { color: #0EA5E9; }
.text-emerald-500 { color: #10B981; }
.text-rose-500 { color: #F43F5E; }
.text-amber-500 { color: #F59E0B; }
</style>
