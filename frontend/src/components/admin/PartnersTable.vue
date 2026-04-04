<template>
  <div class="partners-grid-pro">
    <div class="overflow-x-auto">
      <table class="w-full border-collapse">
        <thead>
          <tr class="table-header">
            <th class="text-left pb-6 pl-2">Identité</th>
            <th class="text-left pb-6">Rendement</th>
            <th class="text-left pb-6">Performance (%)</th>
            <th class="text-left pb-6 px-4">Statut de Certification</th>
            <th class="text-right pb-6 pr-2">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-50">
          <tr v-for="(partner, i) in partners" :key="partner.id" class="partner-row group transition-all duration-300">
            <!-- Identity Cell -->
            <td class="py-6 pl-2">
              <div class="flex items-center gap-5">
                <div class="partner-avatar-ring">
                  <div class="avatar-fallback" :class="avatarGradients[i % avatarGradients.length]">
                    {{ getInitials(partner.name) }}
                  </div>
                </div>
                <div>
                  <p class="name font-bold text-[15px] text-slate-900 group-hover:text-miwa-rivera transition-colors">
                    {{ partner.name }}
                  </p>
                  <p class="email text-[13px] text-slate-400 font-medium">{{ partner.email }}</p>
                </div>
              </div>
            </td>

            <!-- Yield Cell -->
            <td class="py-6 whitespace-nowrap">
              <div class="yield-box">
                <p class="bookings font-extrabold text-[15px] text-slate-800">{{ partner.bookings }} <span class="text-slate-400 font-medium">rés.</span></p>
                <p class="revenue font-bold text-[13px] text-miwa-rivera">{{ partner.revenue }} générés</p>
              </div>
            </td>

            <!-- Trend Cell -->
            <td class="py-6 whitespace-nowrap">
              <div class="flex items-center gap-2">
                <div class="trend-icon-box" :class="partner.trend > 0 ? 'up' : 'down'">
                  <component 
                    :is="partner.trend > 0 ? TrendingUp : TrendingDown" 
                    size="14" 
                    stroke-width="3"
                  />
                </div>
                <span class="trend-value font-extrabold text-[15px]" :class="partner.trend > 0 ? 'text-miwa-emerald' : 'text-red-500'">
                  {{ partner.trend > 0 ? '+' : '' }}{{ partner.trend }}%
                </span>
              </div>
            </td>

            <!-- Status Cell -->
            <td class="py-6 whitespace-nowrap px-4">
              <div 
                class="status-chip-pro"
                :class="partner.status === 'active' ? 'active' : 'inactive'"
              >
                <div class="chip-dot"></div>
                <span>{{ partner.status === 'active' ? 'Certifié MiWa' : 'En attente' }}</span>
              </div>
            </td>

            <!-- CTA Cell -->
            <td class="py-6 whitespace-nowrap text-right pr-2">
              <div class="actions-group flex justify-end gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                <button class="action-btn-mini" title="Détails">
                  <Eye size="16" />
                </button>
                <button class="action-btn-mini" title="Modifier">
                  <Edit size="16" />
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { TrendingUp, TrendingDown, Eye, Edit } from 'lucide-vue-next';

const avatarGradients = [
  'bg-gradient-to-br from-miwa-rivera to-blue-500',
  'bg-gradient-to-br from-miwa-emerald to-teal-500',
  'bg-gradient-to-br from-indigo-500 to-purple-500',
  'bg-gradient-to-br from-orange-400 to-red-500'
];

defineProps({
  partners: {
    type: Array,
    required: true
  }
});

const getInitials = (name) => {
  return name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2);
};
</script>

<style scoped>
.table-header th {
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  color: #94A3B8;
  letter-spacing: 0.15em;
  border-bottom: 2px solid #F8FAFC;
}

.partner-row:hover {
  background: #FDFDFF;
  transform: scale(1.005);
}

/* Avatar Design */
.partner-avatar-ring {
  padding: 3px;
  border-radius: 50%;
  background: white;
  border: 1.5px solid #F1F5F9;
  transition: all 0.3s;
}

.partner-row:hover .partner-avatar-ring {
  border-color: var(--miwa-rivera);
}

.avatar-fallback {
  width: 44px; height: 44px;
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  color: white; font-weight: 900; font-size: 0.8rem; letter-spacing: -0.05em;
}

/* Yield & Trend */
.trend-icon-box {
  width: 28px; height: 28px;
  border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
}
.trend-icon-box.up { background: #ECFDF5; color: #059669; }
.trend-icon-box.down { background: #FEF2F2; color: #DC2626; }

/* Status Chip */
.status-chip-pro {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 18px;
  border-radius: 50px;
  font-size: 0.75rem;
  font-weight: 800;
  letter-spacing: -0.01em;
}

.status-chip-pro.active {
  background: #F0FDF4;
  color: #16A34A;
  border: 1px solid #DCFCE7;
}

.status-chip-pro.inactive {
  background: #F8FAFC;
  color: #94A3B8;
  border: 1px solid #F1F5F9;
}

.chip-dot {
  width: 6px; height: 6px;
  border-radius: 50%;
  background: currentColor;
}

.status-chip-pro.active .chip-dot {
  box-shadow: 0 0 8px #10B981;
}

/* Mini Actions */
.action-btn-mini {
  width: 38px; height: 38px;
  background: white; border: 1px solid #F1F5F9;
  border-radius: 10px; color: #64748B;
  display: flex; align-items: center; justify-content: center;
  cursor: pointer; transition: all 0.2s;
}
.action-btn-mini:hover {
  background: #F8FAFC; color: var(--miwa-rivera); border-color: var(--miwa-rivera); transform: translateY(-2px);
}
</style>
