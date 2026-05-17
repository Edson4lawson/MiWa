<template>
  <div class="nav-item-wrap">
    <button
      @click="$emit('click')"
      class="nav-item"
      :class="[active ? 'nav-item-active' : 'nav-item-default', collapsed ? 'nav-item-collapsed' : '']"
      :title="collapsed ? item.label : ''"
    >
      <!-- Active bar -->
      <div v-if="active" class="active-bar" />

      <!-- Icon -->
      <component
        :is="item.icon"
        :size="18"
        class="nav-icon"
        :class="active ? 'icon-active' : 'icon-default'"
        :stroke-width="active ? 2 : 1.5"
      />

      <!-- Label -->
      <span v-if="!collapsed" class="nav-label">{{ item.label }}</span>

      <!-- Badge -->
      <span v-if="item.badge && !collapsed" class="nav-badge">{{ item.badge }}</span>
    </button>

    <!-- Tooltip when collapsed -->
    <div v-if="collapsed" class="nav-tooltip">{{ item.label }}</div>
  </div>
</template>

<script setup>
defineProps({
  item: { type: Object, required: true },
  active: Boolean,
  collapsed: Boolean,
});
defineEmits(['click']);
</script>

<style scoped>
.nav-item-wrap {
  position: relative;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  padding: 9px 10px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 500;
  background: none;
  border: none;
  cursor: pointer;
  transition: all 150ms ease;
  position: relative;
  text-align: left;
}

.nav-item-collapsed {
  justify-content: center;
  padding: 9px;
}

.nav-item-active {
  background: rgba(45, 156, 219, 0.1);
  color: var(--miwa-400);
}

.nav-item-default {
  color: var(--neutral-500);
}

.nav-item-default:hover {
  background: rgba(255, 255, 255, 0.05);
  color: var(--neutral-200);
}

/* Active indicator bar */
.active-bar {
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 3px;
  height: 18px;
  border-radius: 0 3px 3px 0;
  background: var(--miwa-500);
  box-shadow: 0 0 8px rgba(45, 156, 219, 0.5);
}

.nav-icon {
  flex-shrink: 0;
  transition: transform 150ms ease;
}
.nav-item:hover .nav-icon { transform: scale(1.05); }
.icon-active { color: var(--miwa-400); }
.icon-default { color: inherit; }

.nav-label {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.nav-badge {
  font-size: 10px;
  font-weight: 600;
  padding: 1px 6px;
  border-radius: 99px;
  background: rgba(45, 156, 219, 0.15);
  color: var(--miwa-400);
  margin-left: auto;
}

/* Tooltip for collapsed state */
.nav-tooltip {
  position: absolute;
  left: calc(100% + 10px);
  top: 50%;
  transform: translateY(-50%);
  background: var(--surface-overlay);
  border: 1px solid var(--border-default);
  border-radius: 8px;
  padding: 5px 12px;
  font-size: 12px;
  font-weight: 500;
  color: var(--neutral-200);
  white-space: nowrap;
  pointer-events: none;
  opacity: 0;
  transition: opacity 150ms ease, transform 150ms ease;
  transform: translateY(-50%) translateX(-4px);
  z-index: 100;
  box-shadow: var(--shadow-md);
}

.nav-item-wrap:hover .nav-tooltip {
  opacity: 1;
  transform: translateY(-50%) translateX(0);
}
</style>
