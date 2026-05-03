<template>
  <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8 hover:border-[var(--border-hover)] transition-colors group">
    <div class="flex items-start justify-between">
      <div>
        <p class="text-sm text-[var(--neutral-500)] font-medium mb-3">{{ title }}</p>
        <p class="text-3xl font-semibold text-[var(--neutral-200)] tracking-tight">
          <template v-if="loading">
            <span class="skeleton inline-block w-24 h-8 rounded" />
          </template>
          <template v-else>{{ value }}</template>
        </p>
      </div>
      <div class="w-11 h-11 rounded-lg flex items-center justify-center shrink-0" :class="iconBgClass">
        <component :is="icon" :size="20" :class="iconColorClass" stroke-width="1.5" />
      </div>
    </div>
    <div v-if="change" class="flex items-center gap-3 mt-5 pt-5 border-t border-[var(--border-default)]">
      <span class="inline-flex items-center gap-1.5 text-sm font-medium" :class="trend === 'up' ? 'text-[var(--success)]' : 'text-[var(--error)]'">
        <TrendingUp v-if="trend === 'up'" :size="14" />
        <TrendingDown v-else :size="14" />
        {{ change }}
      </span>
      <span class="text-sm text-[var(--neutral-600)]">vs mois dernier</span>
    </div>
  </div>
</template>

<script setup>
import { TrendingUp, TrendingDown } from 'lucide-vue-next';

defineProps({
  title: String,
  value: [String, Number],
  change: String,
  trend: { type: String, default: 'up' },
  icon: Object,
  iconBgClass: { type: String, default: 'bg-[var(--miwa-500)]/10' },
  iconColorClass: { type: String, default: 'text-[var(--miwa-500)]' },
  loading: Boolean,
});
</script>
