<template>
  <div>
    <label v-if="label" :for="id" class="block text-sm text-[var(--neutral-400)] font-medium mb-2">{{ label }}</label>
    <select
      :id="id"
      :value="modelValue"
      @change="$emit('update:modelValue', $event.target.value)"
      :disabled="disabled"
      class="select-chevron w-full bg-[var(--surface-base)] border border-[var(--border-default)] rounded-lg px-4 pr-10 text-sm text-[var(--neutral-200)] focus:outline-none focus:border-[var(--border-focus)] focus:ring-1 focus:ring-[var(--miwa-500)]/20 transition-all duration-150 disabled:opacity-50 appearance-none cursor-pointer"
      :class="sizeClasses[size]"
    >
      <option v-if="placeholder" value="" disabled>{{ placeholder }}</option>
      <slot />
    </select>
  </div>
</template>

<script setup>
defineProps({
  modelValue: { type: [String, Number], default: '' },
  label: String,
  id: String,
  placeholder: String,
  disabled: Boolean,
  size: { type: String, default: 'md' },
});

defineEmits(['update:modelValue']);

const sizeClasses = { sm: 'h-8 text-[13px]', md: 'h-10 text-[14px]', lg: 'h-12 text-[15px]' };
</script>

<style scoped>
.select-chevron {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%2364748B' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 12px center;
}
</style>
