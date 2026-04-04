<template>
  <div class="stat-card-pro group">
    <!-- Top Row: Icon & Title -->
    <div class="stat-header">
      <div class="icon-square" :class="color">
        <component :is="icon" class="icon" :size="20" stroke-width="2.5" />
      </div>
      <p class="title">{{ title }}</p>
    </div>

    <!-- Main Value -->
    <div class="stat-body">
      <h3 class="value">{{ value }}</h3>
      
      <!-- Trend Analysis -->
      <div v-if="trend" class="trend-wrapper">
        <div class="trend-badge" :class="trend.isPositive ? 'up' : 'down'">
          <component :is="trend.isPositive ? ArrowUpRight : ArrowDownRight" :size="12" stroke-width="4" />
          <span>{{ Math.abs(trend.value) }}%</span>
        </div>
        <span class="trend-context">vs mois précédent</span>
      </div>
    </div>

    <!-- Background Decoration (Subtle wave) -->
    <div class="stat-wave" :class="color"></div>
  </div>
</template>

<script setup>
import { ArrowUpRight, ArrowDownRight } from 'lucide-vue-next';

const props = defineProps({
  title: String,
  value: [String, Number],
  icon: [Object, Function],
  trend: Object,
  color: {
    type: String,
    default: 'blue'
  }
});
</script>

<style scoped>
.stat-card-pro {
  background: white;
  border-radius: 32px;
  padding: 32px;
  border: 1px solid #F1F5F9;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02), 0 2px 4px -1px rgba(0, 0, 0, 0.01);
  transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 200px;
}

.stat-card-pro:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.08);
  border-color: #E2E8F0;
}

.stat-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.icon-square {
  width: 44px; height: 44px;
  border-radius: 14px;
  display: flex; align-items: center; justify-content: center;
  transition: all 0.4s ease;
}

/* Colors ICON */
.blue .icon-square { background: #EEF2FF; color: #2D9CDB; }
.green .icon-square { background: #ECFDF5; color: #10B981; }
.purple .icon-square { background: #F5F3FF; color: #8B5CF6; }
.orange .icon-square { background: #FFF7ED; color: #F59E0B; }

.stat-card-pro:hover .icon-square {
  transform: scale(1.1);
  background: white;
  box-shadow: 0 10px 20px rgba(0,0,0,0.05);
}

.title {
  font-size: 0.9rem;
  font-weight: 700;
  color: #64748B;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Body */
.value {
  font-family: 'Outfit', sans-serif;
  font-size: 2.4rem;
  font-weight: 800;
  color: #0F172A;
  margin-bottom: 12px;
  letter-spacing: -0.01em;
}

.trend-wrapper {
  display: flex;
  align-items: center;
  gap: 12px;
}

.trend-badge {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 4px 8px;
  border-radius: 8px;
  font-size: 0.75rem;
  font-weight: 800;
}

.trend-badge.up { background: #ECFDF5; color: #10B981; }
.trend-badge.down { background: #FEF2F2; color: #EF4444; }

.trend-context {
  font-size: 0.75rem;
  font-weight: 600;
  color: #94A3B8;
}

/* Decorative Wave */
.stat-wave {
  position: absolute;
  bottom: -10px; right: -10px;
  width: 100px; height: 100px;
  background: currentColor;
  opacity: 0.03;
  border-radius: 50%;
  transition: all 0.6s ease;
}

.stat-card-pro:hover .stat-wave {
  transform: scale(1.5) translate(-10px, -10px);
  opacity: 0.06;
}

/* Specific colors for wave */
.blue .stat-wave { color: #2D9CDB; }
.green .stat-wave { color: #10B981; }
.purple .stat-wave { color: #8B5CF6; }
.orange .stat-wave { color: #F59E0B; }
</style>
