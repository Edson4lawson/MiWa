<template>
  <button
    @click="$emit('click')"
    class="flex items-center w-full rounded-xl transition-all duration-200 group relative"
    :class="[
      active
        ? 'bg-[#2D9CDB]/10 text-[#2D9CDB]'
        : 'text-[#9CA3AF] hover:bg-white/5 hover:text-[#E5E7EB]',
      collapsed ? 'justify-center p-3.5' : 'gap-3.5 px-4 py-3'
    ]"
  >
    <!-- Active Indicator -->
    <div 
      v-if="active"
      class="absolute left-0 top-1/2 -translate-y-1/2 w-[3px] h-6 bg-[#2D9CDB] rounded-r-full"
    ></div>
    
    <!-- Icon -->
    <component 
      :is="item.icon" 
      :size="collapsed ? 20 : 18" 
      :stroke-width="active ? 2 : 1.5"
    />
    
    <!-- Label -->
    <span v-if="!collapsed" class="text-[14px] font-medium">
      {{ item.label }}
    </span>

    <!-- Tooltip for collapsed state -->
    <div v-if="collapsed" class="absolute left-full ml-3 px-3 py-2 bg-[#1F2937] rounded-lg text-[13px] text-white whitespace-nowrap opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all z-50 border border-[rgba(255,255,255,0.06)]">
      {{ item.label }}
    </div>
  </button>
</template>

<script setup>
defineProps({
  item: Object,
  active: Boolean,
  collapsed: Boolean
});
defineEmits(['click']);
</script>
