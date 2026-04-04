<template>
  <div class="recent-activity-timeline h-full flex flex-col">
    <div class="timeline-container relative flex-1">
      <!-- Vertical Connection Line -->
      <div class="line-trace absolute left-[27px] top-6 bottom-6 w-[1px] bg-slate-100"></div>

      <!-- Activity Items -->
      <div class="activity-items space-y-7">
        <div v-for="activity in activities" :key="activity.id" class="activity-node group flex items-start gap-6 relative z-10">
          
          <!-- State Indicator : Icon with Glow -->
          <div class="node-indicator" :class="activity.type">
            <component :is="config[activity.type]?.icon || Calendar" class="icon" :size="20" stroke-width="2.5" />
            <div class="indicator-glow"></div>
          </div>

          <!-- Description Section -->
          <div class="node-content flex-1 min-w-0">
            <div class="flex items-center justify-between mb-1">
              <h4 class="title font-extrabold text-[15px] text-slate-800 tracking-tight group-hover:text-miwa-rivera transition-colors">
                {{ activity.title }}
              </h4>
              <span class="timestamp text-[11px] font-bold text-slate-400 uppercase tracking-widest">{{ activity.time }}</span>
            </div>
            <p class="description text-[13.5px] text-slate-500 font-medium leading-relaxed truncate">{{ activity.description }}</p>
          </div>

          <!-- Right: Visual Dot (Luxury detail) -->
          <div class="node-end opacity-0 group-hover:opacity-100 transition-opacity">
            <div class="dot-luxury"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Calendar, MapPin, User, DollarSign, CreditCard } from 'lucide-vue-next';

defineProps({
  activities: {
    type: Array,
    required: true
  }
});

const config = {
  booking: { icon: Calendar, color: 'blue' },
  itinerary: { icon: MapPin, color: 'purple' },
  user: { icon: User, color: 'green' },
  payment: { icon: CreditCard, color: 'orange' }
};
</script>

<style scoped>
.timeline-container {
  padding-right: 10px;
}

.line-trace {
  z-index: 0;
  background: linear-gradient(180deg, #F1F5F9 0%, #F1F5F9 80%, transparent 100%);
}

/* Node Design */
.node-indicator {
  width: 54px; height: 54px;
  border-radius: 16px;
  display: flex; align-items: center; justify-content: center;
  position: relative;
  background: white;
  border: 1px solid #F1F5F9;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.activity-node:hover .node-indicator {
  transform: scale(1.1) rotate(5deg);
  border-color: #E2E8F0;
  box-shadow: 0 10px 25px rgba(0,0,0,0.05);
}

.node-indicator .icon { transition: transform 0.4s; z-index: 2; }
.activity-node:hover .node-indicator .icon { transform: scale(1.1); }

/* Activity Colors */
.node-indicator.booking { color: #2D9CDB; }
.node-indicator.itinerary { color: #8B5CF6; }
.node-indicator.user { color: #10B981; }
.node-indicator.payment { color: #F59E0B; }

/* Glow effects */
.indicator-glow {
  position: absolute; inset: 0; border-radius: 16px; opacity: 0; transition: opacity 0.4s ease;
}

.activity-node:hover .indicator-glow { opacity: 0.1; }
.booking .indicator-glow { background: #2D9CDB; }
.itinerary .indicator-glow { background: #8B5CF6; }
.user .indicator-glow { background: #10B981; }
.payment .indicator-glow { background: #F59E0B; }

/* Content */
.title { letter-spacing: -0.01em; }
.timestamp { font-variant-numeric: tabular-nums; }

/* Luxury Dot */
.dot-luxury {
  width: 8px; height: 8px;
  border-radius: 50%;
  background: var(--miwa-rivera);
  box-shadow: 0 0 10px var(--miwa-rivera);
}
</style>
