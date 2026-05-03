<template>
  <div
    class="bg-[var(--surface-raised)] rounded-xl border border-[var(--border-default)] transition-colors duration-200"
    :class="[interactive ? 'hover:border-[var(--border-hover)] cursor-pointer' : '', padding ? '' : 'p-0']"
  >
    <!-- Header -->
    <div v-if="title || $slots.header" class="px-6 py-5 border-b border-[var(--border-default)] flex items-center justify-between">
      <div>
        <h3 class="text-base font-semibold text-[var(--neutral-200)]">{{ title }}</h3>
        <p v-if="subtitle" class="text-sm text-[var(--neutral-500)] mt-1">{{ subtitle }}</p>
      </div>
      <slot name="header-actions" />
    </div>

    <!-- Body -->
    <div :class="padding ? 'p-6' : ''">
      <slot />
    </div>

    <!-- Footer -->
    <div v-if="$slots.footer" class="px-6 py-4 border-t border-[var(--border-default)]">
      <slot name="footer" />
    </div>
  </div>
</template>

<script setup>
defineProps({
  title: String,
  subtitle: String,
  interactive: Boolean,
  padding: { type: Boolean, default: true },
});
</script>
