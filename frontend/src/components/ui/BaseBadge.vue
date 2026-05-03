<template>
  <span
    class="inline-flex items-center gap-1.5 font-medium"
    :class="[variantClasses[variant], sizeClasses[size]]"
  >
    <span v-if="dot" class="w-1.5 h-1.5 rounded-full" :class="dotClasses[variant]" />
    <slot />
  </span>
</template>

<script setup>
defineProps({
  variant: { type: String, default: 'default', validator: v => ['default', 'success', 'warning', 'error', 'info', 'primary'].includes(v) },
  size: { type: String, default: 'md', validator: v => ['sm', 'md'].includes(v) },
  dot: Boolean,
});

const variantClasses = {
  default: 'bg-[rgba(255,255,255,0.08)] text-[var(--neutral-300)] border border-[rgba(255,255,255,0.1)]',
  success: 'bg-[var(--success-light)] text-[var(--success)] border border-[var(--success-border)]',
  warning: 'bg-[var(--warning-light)] text-[var(--warning)] border border-[var(--warning-border)]',
  error: 'bg-[var(--error-light)] text-[var(--error)] border border-[var(--error-border)]',
  info: 'bg-[var(--info-light)] text-[var(--info)] border border-[var(--info-border)]',
  primary: 'bg-[var(--miwa-500)]/10 text-[var(--miwa-400)] border border-[var(--miwa-500)]/20',
};

const dotClasses = {
  default: 'bg-[var(--neutral-400)]',
  success: 'bg-[var(--success)]',
  warning: 'bg-[var(--warning)]',
  error: 'bg-[var(--error)]',
  info: 'bg-[var(--info)]',
  primary: 'bg-[var(--miwa-400)]',
};

const sizeClasses = {
  sm: 'px-2 py-0.5 text-[11px] rounded',
  md: 'px-2.5 py-1 text-[12px] rounded-md',
};
</script>
