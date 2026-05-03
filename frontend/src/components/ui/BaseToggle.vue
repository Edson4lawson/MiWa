<template>
  <button
    type="button"
    role="switch"
    :aria-checked="modelValue"
    @click="$emit('update:modelValue', !modelValue)"
    class="relative inline-flex shrink-0 cursor-pointer rounded-full transition-colors duration-200 focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 focus-visible:ring-offset-[var(--surface-base)] focus-visible:ring-[var(--miwa-500)]"
    :class="[modelValue ? activeColor : 'bg-[rgba(255,255,255,0.1)]', sizeClasses[size].track]"
    :disabled="disabled"
  >
    <span
      class="pointer-events-none rounded-full bg-white shadow transition-all duration-200"
      :class="[modelValue ? sizeClasses[size].dotActive : sizeClasses[size].dotInactive, sizeClasses[size].dot]"
    />
  </button>
</template>

<script setup>
defineProps({
  modelValue: Boolean,
  disabled: Boolean,
  size: { type: String, default: 'md' },
  color: { type: String, default: 'primary' },
});

defineEmits(['update:modelValue']);

const activeColor = 'bg-[var(--miwa-500)]';

const sizeClasses = {
  sm: { track: 'w-9 h-5', dot: 'w-3.5 h-3.5 mt-[3px]', dotActive: 'translate-x-[18px]', dotInactive: 'translate-x-[3px]' },
  md: { track: 'w-11 h-6', dot: 'w-4 h-4 mt-[4px]', dotActive: 'translate-x-[22px]', dotInactive: 'translate-x-[4px]' },
};
</script>
