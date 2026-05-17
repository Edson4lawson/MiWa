<template>
  <div
    class="kpi-card group"
    :style="{ '--accent-color': accentColor, '--accent-rgb': accentRgb }"
  >
    <!-- Top glow accent bar -->
    <div class="kpi-accent-bar" />

    <!-- Card Body -->
    <div class="kpi-body">
      <!-- Icon -->
      <div class="kpi-icon-wrap">
        <component :is="icon" :size="20" stroke-width="1.75" class="kpi-icon" />
      </div>

      <!-- Content -->
      <div class="kpi-content">
        <p class="kpi-label">{{ title }}</p>
        <p class="kpi-value">
          <span v-if="loading" class="skeleton-value" />
          <span v-else class="kpi-number">{{ value }}</span>
        </p>
      </div>
    </div>

    <!-- Footer Trend -->
    <div v-if="change || loading" class="kpi-footer">
      <template v-if="loading">
        <span class="skeleton-tag" />
      </template>
      <template v-else>
        <span class="kpi-trend" :class="trend === 'up' ? 'trend-up' : 'trend-down'">
          <TrendingUp v-if="trend === 'up'" :size="13" />
          <TrendingDown v-else :size="13" />
          {{ change }}
        </span>
        <span class="kpi-trend-label">vs mois dernier</span>
      </template>
    </div>

    <!-- Hover shimmer overlay -->
    <div class="kpi-shimmer" />
  </div>
</template>

<script setup>
import { TrendingUp, TrendingDown } from 'lucide-vue-next';

const props = defineProps({
  title: String,
  value: [String, Number],
  change: String,
  trend: { type: String, default: 'up' },
  icon: Object,
  accentColor: { type: String, default: '#2D9CDB' },
  accentRgb: { type: String, default: '45, 156, 219' },
  loading: Boolean,
});
</script>

<style scoped>
.kpi-card {
  position: relative;
  background: var(--surface-raised);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-xl);
  padding: 0;
  overflow: hidden;
  cursor: default;
  transition: border-color var(--transition-slow), box-shadow var(--transition-slow), transform var(--transition-slow);
}

.kpi-card:hover {
  border-color: rgba(var(--accent-rgb), 0.3);
  box-shadow: 0 0 0 1px rgba(var(--accent-rgb), 0.1), 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 24px rgba(var(--accent-rgb), 0.08);
  transform: translateY(-2px);
}

/* Top accent bar */
.kpi-accent-bar {
  height: 3px;
  background: linear-gradient(90deg, var(--accent-color), transparent);
  opacity: 0;
  transition: opacity var(--transition-slow);
}

.kpi-card:hover .kpi-accent-bar {
  opacity: 1;
}

.kpi-body {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 24px 24px 16px;
}

.kpi-icon-wrap {
  width: 44px;
  height: 44px;
  border-radius: var(--radius-lg);
  background: rgba(var(--accent-rgb), 0.1);
  border: 1px solid rgba(var(--accent-rgb), 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: background var(--transition-slow), box-shadow var(--transition-slow);
}

.kpi-card:hover .kpi-icon-wrap {
  background: rgba(var(--accent-rgb), 0.18);
  box-shadow: 0 0 12px rgba(var(--accent-rgb), 0.2);
}

.kpi-icon {
  color: var(--accent-color);
}

.kpi-content {
  flex: 1;
  min-width: 0;
}

.kpi-label {
  font-size: 12px;
  font-weight: 500;
  color: var(--neutral-500);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 6px;
}

.kpi-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--neutral-100);
  letter-spacing: -0.02em;
  line-height: 1;
}

.kpi-number {
  background: linear-gradient(135deg, #fff 60%, rgba(var(--accent-rgb), 0.8));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.skeleton-value {
  display: inline-block;
  width: 100px;
  height: 28px;
  border-radius: 6px;
  background: linear-gradient(90deg, rgba(255,255,255,0.04) 25%, rgba(255,255,255,0.08) 50%, rgba(255,255,255,0.04) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}

.skeleton-tag {
  display: inline-block;
  width: 80px;
  height: 20px;
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(255,255,255,0.04) 25%, rgba(255,255,255,0.08) 50%, rgba(255,255,255,0.04) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}

.kpi-footer {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px 20px;
  border-top: 1px solid var(--border-default);
}

.kpi-trend {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 13px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: var(--radius-full);
}

.trend-up {
  color: var(--success);
  background: var(--success-light);
}

.trend-down {
  color: var(--error);
  background: var(--error-light);
}

.kpi-trend-label {
  font-size: 12px;
  color: var(--neutral-600);
}

/* Shimmer overlay on hover */
.kpi-shimmer {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(var(--accent-rgb), 0.03) 0%, transparent 60%);
  opacity: 0;
  transition: opacity var(--transition-slow);
  pointer-events: none;
}

.kpi-card:hover .kpi-shimmer {
  opacity: 1;
}

@keyframes shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}
</style>
