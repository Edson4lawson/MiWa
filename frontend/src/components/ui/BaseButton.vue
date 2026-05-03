<template>
  <button
    :class="[baseClasses, variantClasses[variant], sizeClasses[size], { 'opacity-50 cursor-not-allowed': disabled, 'w-full': block }]"
    :disabled="disabled || loading"
    v-bind="$attrs"
  >
    <Loader2 v-if="loading" :size="16" class="animate-spin shrink-0" />
    <slot v-else name="icon-left" />
    <span v-if="$slots.default"><slot /></span>
    <slot name="icon-right" />
  </button>
</template>

<script setup>
import { Loader2 } from 'lucide-vue-next';

defineProps({
  variant: { type: String, default: 'primary', validator: v => ['primary', 'secondary', 'danger', 'ghost', 'icon'].includes(v) },
  size: { type: String, default: 'md', validator: v => ['sm', 'md', 'lg'].includes(v) },
  disabled: Boolean,
  loading: Boolean,
  block: Boolean,
});

const baseClasses = 'inline-flex items-center justify-center gap-2 font-medium rounded-lg transition-all duration-150 focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 focus-visible:ring-offset-[var(--surface-base)] focus-visible:ring-[var(--miwa-500)] shrink-0 cursor-pointer';

const variantClasses = {
  primary: 'bg-[var(--miwa-500)] text-white hover:bg-[var(--miwa-600)] active:bg-[var(--miwa-700)]',
  secondary: 'bg-[rgba(255,255,255,0.06)] text-[var(--neutral-200)] border border-[var(--border-default)] hover:bg-[rgba(255,255,255,0.1)] hover:border-[var(--border-hover)]',
  danger: 'bg-[var(--error-light)] text-[var(--error)] border border-[var(--error-border)] hover:bg-[rgba(239,68,68,0.2)]',
  ghost: 'text-[var(--neutral-400)] hover:text-[var(--neutral-200)] hover:bg-[rgba(255,255,255,0.06)]',
  icon: 'text-[var(--neutral-400)] hover:text-[var(--neutral-200)] hover:bg-[rgba(255,255,255,0.06)]',
};

const sizeClasses = {
  sm: 'h-8 px-3 text-[13px]',
  md: 'h-9 px-4 text-[14px]',
  lg: 'h-11 px-6 text-[15px]',
};
</script>
