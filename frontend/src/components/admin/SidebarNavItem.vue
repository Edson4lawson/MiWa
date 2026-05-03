<template>
  <button
    @click="$emit('click')"
    class="flex items-center gap-3 w-full px-3 py-2.5 rounded-lg text-sm font-medium transition-all duration-150 relative group"
    :class="[
      active
        ? 'bg-[var(--miwa-500)]/10 text-[var(--miwa-400)]'
        : 'text-[var(--neutral-400)] hover:text-[var(--neutral-200)] hover:bg-[rgba(255,255,255,0.04)]',
      collapsed ? 'justify-center' : ''
    ]"
    :title="collapsed ? item.label : ''"
  >
    <!-- Active indicator -->
    <div
      v-if="active"
      class="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-5 rounded-r-full bg-[var(--miwa-500)]"
    />

    <component :is="item.icon" :size="18" class="shrink-0" :stroke-width="active ? 2 : 1.5" />
    <span v-if="!collapsed" class="truncate">{{ item.label }}</span>

    <!-- Badge -->
    <span
      v-if="item.badge && !collapsed"
      class="ml-auto text-[10px] font-medium px-1.5 py-0.5 rounded bg-[var(--miwa-500)]/15 text-[var(--miwa-400)]"
    >
      {{ item.badge }}
    </span>
  </button>
</template>

<script setup>
defineProps({
  item: { type: Object, required: true },
  active: Boolean,
  collapsed: Boolean,
});

defineEmits(['click']);
</script>
