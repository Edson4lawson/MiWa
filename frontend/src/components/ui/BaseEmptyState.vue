<template>
  <div class="flex flex-col items-center justify-center py-16 px-6 text-center">
    <div class="w-16 h-16 rounded-2xl bg-[rgba(255,255,255,0.04)] border border-[var(--border-default)] flex items-center justify-center mb-5">
      <component :is="icon" :size="28" class="text-[var(--neutral-500)]" />
    </div>
    <h3 class="text-lg font-semibold text-[var(--neutral-200)] mb-2">{{ title }}</h3>
    <p class="text-sm text-[var(--neutral-500)] max-w-sm mb-6">{{ description }}</p>
    <slot name="action" />
  </div>
</template>

<script setup>
import { Inbox } from 'lucide-vue-next';

defineProps({
  title: { type: String, default: 'Aucun résultat' },
  description: { type: String, default: 'Aucune donnée à afficher pour le moment.' },
  icon: { type: Object, default: () => Inbox },
});
</script>
