<template>
  <div class="animate-pulse space-y-3">
    <div
      v-for="n in lines"
      :key="n"
      class="skeleton"
      :class="heightClass"
      :style="{ width: n === lines ? '60%' : '100%' }"
    />
  </div>
</template>

<script setup>
defineProps({
  lines: { type: Number, default: 3 },
  height: { type: String, default: 'md', validator: v => ['sm', 'md', 'lg', 'xl'].includes(v) },
});

const heightClass = { sm: 'h-3', md: 'h-4', lg: 'h-6', xl: 'h-10' };
</script>
