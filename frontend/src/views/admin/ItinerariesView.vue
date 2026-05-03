<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <div class="flex items-center justify-between mb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Itinéraires IA</h1>
        <p class="text-[15px] text-[var(--neutral-500)] mt-2">Circuits générés par intelligence artificielle</p>
      </div>
      <div class="flex items-center gap-4">
        <BaseButton variant="secondary">Exporter CSV</BaseButton>
        <BaseButton variant="primary"><template #icon-left><Plus :size="16" /></template>Nouvel itinéraire</BaseButton>
      </div>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
      <div v-for="s in summaryStats" :key="s.label" class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <p class="text-[12px] text-[var(--neutral-500)] uppercase tracking-wider mb-3">{{ s.label }}</p>
        <p class="text-2xl font-semibold text-[var(--neutral-200)]">{{ s.value }}</p>
        <p class="text-[13px] mt-3" :class="s.color">{{ s.sub }}</p>
      </div>
    </div>

    <div class="flex items-center gap-5">
      <BaseInput v-model="searchQuery" placeholder="Rechercher..." class="flex-1 max-w-md">
        <template #icon-left><Search :size="16" /></template>
      </BaseInput>
      <BaseSelect v-model="filterStatus">
        <option value="">Tous les statuts</option>
        <option value="active">En cours</option>
        <option value="completed">Complété</option>
      </BaseSelect>
    </div>

    <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
      <table v-if="filtered.length" class="w-full">
        <thead>
          <tr class="border-b border-[var(--border-default)]">
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase">Client</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase">Destination</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase">Durée</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase">Statut</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-[var(--border-default)]">
          <tr v-for="item in filtered" :key="item.id" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors">
            <td class="px-10 py-6"><div class="flex items-center gap-4"><BaseAvatar :name="item.client" size="sm" /><span class="text-sm text-[var(--neutral-200)]">{{ item.client }}</span></div></td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-200)]">{{ item.destination }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)]">{{ item.duration }} jours</td>
            <td class="px-10 py-6"><BaseBadge :variant="item.status === 'completed' ? 'success' : 'info'">{{ item.status === 'completed' ? 'Complété' : 'En cours' }}</BaseBadge></td>
            <td class="px-10 py-6"><div class="flex gap-2"><BaseButton variant="ghost" size="sm"><Eye :size="16" /></BaseButton><BaseButton variant="ghost" size="sm"><Trash2 :size="16" /></BaseButton></div></td>
          </tr>
        </tbody>
      </table>
      <BaseEmptyState v-else title="Aucun itinéraire" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { Plus, Search, Eye, Trash2 } from 'lucide-vue-next';
import { api } from '../../services/api';
import BaseButton from '../../components/ui/BaseButton.vue';
import BaseInput from '../../components/ui/BaseInput.vue';
import BaseSelect from '../../components/ui/BaseSelect.vue';
import BaseAvatar from '../../components/ui/BaseAvatar.vue';
import BaseBadge from '../../components/ui/BaseBadge.vue';
import BaseEmptyState from '../../components/ui/BaseEmptyState.vue';

const searchQuery = ref('');
const filterStatus = ref('');
const itineraries = ref([]);
const summaryStats = [
  { label: 'Total générés', value: '1,429', sub: '+128 ce mois', color: 'text-[var(--success)]' },
  { label: 'En cours', value: '342', sub: '24%', color: 'text-[var(--info)]' },
  { label: 'Complétés', value: '987', sub: '69%', color: 'text-[var(--success)]' },
  { label: 'Satisfaction', value: '4.8/5', sub: '+0.2', color: 'text-[var(--success)]' },
];

const filtered = computed(() => itineraries.value.filter(i => {
  const s = searchQuery.value.toLowerCase();
  return (!s || i.client.toLowerCase().includes(s) || i.destination.toLowerCase().includes(s)) && (!filterStatus.value || i.status === filterStatus.value);
}));

onMounted(async () => {
  try {
    const data = await api.get('/admin/itineraries');
    const items = data?.data || data || [];
    if (items && Array.isArray(items)) {
      itineraries.value = items.map(t => ({ id: t.id, client: t.title || 'Voyage', destination: t.location || 'Bénin', duration: t.duration || 3, status: 'active' }));
    }
  } catch { /* use fallback */ }
  if (!itineraries.value.length) {
    itineraries.value = [
      { id: 1, client: 'Marie Dupont', destination: 'Cotonou', duration: 7, status: 'active' },
      { id: 2, client: 'Jean Martin', destination: 'Ouidah', duration: 5, status: 'completed' },
      { id: 3, client: 'Sophie Leroy', destination: 'Porto-Novo', duration: 4, status: 'active' },
      { id: 4, client: 'Pierre Durand', destination: 'Grand-Popo', duration: 3, status: 'completed' },
      { id: 5, client: 'Claire Bernard', destination: 'Abomey', duration: 6, status: 'active' },
    ];
  }
});
</script>
