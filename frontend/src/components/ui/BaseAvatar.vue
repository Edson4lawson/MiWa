<template>
  <div
    class="rounded-full flex items-center justify-center shrink-0 font-semibold"
    :class="[sizeClasses[size], colorClasses]"
  >
    <img v-if="src" :src="src" :alt="alt" class="w-full h-full rounded-full object-cover" />
    <span v-else>{{ initials }}</span>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  src: String,
  alt: { type: String, default: '' },
  name: { type: String, default: '' },
  size: { type: String, default: 'md', validator: v => ['sm', 'md', 'lg', 'xl'].includes(v) },
  color: { type: String, default: 'primary' },
});

const initials = computed(() => {
  if (!props.name) return '?';
  return props.name.split(' ').map(w => w.charAt(0).toUpperCase()).slice(0, 2).join('');
});

const sizeClasses = {
  sm: 'w-8 h-8 text-[11px]',
  md: 'w-10 h-10 text-[13px]',
  lg: 'w-12 h-12 text-[14px]',
  xl: 'w-16 h-16 text-[18px]',
};

const colorClasses = computed(() => {
  if (props.src) return '';
  return 'bg-[var(--miwa-500)]/10 text-[var(--miwa-400)] border border-[var(--miwa-500)]/20';
});
</script>
