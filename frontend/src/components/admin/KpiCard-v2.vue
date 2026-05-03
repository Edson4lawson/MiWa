<template>
  <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6 hover:border-[rgba(255,255,255,0.1)] transition-colors">
    <div class="flex items-start justify-between gap-4">
      <div>
        <p class="text-[14px] text-[#9CA3AF] font-medium">{{ title }}</p>
        <p class="text-[32px] font-semibold text-[#E5E7EB] mt-3">{{ value }}</p>

        <!-- Trend -->
        <div class="flex items-center gap-2 mt-4">
          <span
            class="inline-flex items-center gap-1 text-[14px] font-medium"
            :class="trend === 'up' ? 'text-[#10B981]' : 'text-red-400'"
          >
            <TrendingUp v-if="trend === 'up'" :size="16" />
            <TrendingDown v-else :size="16" />
            {{ change }}
          </span>
          <span class="text-[13px] text-[#64748B]">vs mois dernier</span>
        </div>
      </div>

      <!-- Icon -->
      <div class="w-12 h-12 rounded-xl bg-[#2D9CDB]/10 flex items-center justify-center shrink-0">
        <component :is="icon" :size="24" class="text-[#2D9CDB]" stroke-width="1.5" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { TrendingUp, TrendingDown } from 'lucide-vue-next';

defineProps({
  title: String,
  value: String,
  change: String,
  trend: {
    type: String,
    default: 'up'
  },
  icon: Object
});
</script>
