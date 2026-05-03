<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <!-- Header -->
    <div class="flex items-center justify-between mb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Membres</h1>
        <p class="text-[15px] text-[var(--neutral-500)] mt-2">Gestion des comptes utilisateurs</p>
      </div>
      <div class="flex items-center gap-4">
        <BaseButton variant="secondary"><template #icon-left><Download :size="16" /></template>Exporter CSV</BaseButton>
        <BaseButton variant="primary"><template #icon-left><Plus :size="16" /></template>Nouveau membre</BaseButton>
      </div>
    </div>

    <!-- Stats -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
      <div v-for="s in stats" :key="s.label" class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <p class="text-[12px] text-[var(--neutral-500)] uppercase tracking-wider mb-3">{{ s.label }}</p>
        <p class="text-2xl font-semibold text-[var(--neutral-200)]">{{ s.value }}</p>
        <p class="text-[13px] mt-3" :class="s.trendColor">{{ s.trend }}</p>
      </div>
    </div>

    <!-- Filters -->
    <div class="flex items-center gap-5">
      <BaseInput v-model="search" placeholder="Rechercher un membre..." class="flex-1 max-w-md">
        <template #icon-left><Search :size="16" /></template>
      </BaseInput>
      <BaseSelect v-model="filterRole">
        <option value="">Tous les rôles</option>
        <option value="admin">Admin</option>
        <option value="user">Utilisateur</option>
      </BaseSelect>
    </div>

    <!-- Table -->
    <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
      <div v-if="loading" class="p-10 flex flex-col gap-5">
        <div v-for="n in 6" :key="n" class="flex items-center gap-5">
          <div class="skeleton w-10 h-10 rounded-full" />
          <div class="flex-1 flex flex-col gap-2"><div class="skeleton h-3 w-32 rounded" /><div class="skeleton h-3 w-48 rounded" /></div>
        </div>
      </div>

      <table v-else-if="filteredUsers.length" class="w-full">
        <thead>
          <tr class="border-b border-[var(--border-default)]">
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Membre</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Rôle</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Voyages</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Inscription</th>
            <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Statut</th>
            <th class="px-10 py-5"></th>
          </tr>
        </thead>
        <tbody class="divide-y divide-[var(--border-default)]">
          <tr v-for="user in filteredUsers" :key="user.id" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors group">
            <td class="px-10 py-6">
              <div class="flex items-center gap-4">
                <BaseAvatar :name="user.name" size="sm" />
                <div>
                  <p class="text-sm font-medium text-[var(--neutral-200)] mb-1">{{ user.name }}</p>
                  <p class="text-[12px] text-[var(--neutral-500)]">{{ user.email }}</p>
                </div>
              </div>
            </td>
            <td class="px-10 py-6"><BaseBadge :variant="user.role === 'admin' ? 'primary' : 'default'">{{ user.role }}</BaseBadge></td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)]">{{ user.trips }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)]">{{ user.joinDate }}</td>
            <td class="px-10 py-6"><BaseBadge variant="success" :dot="true">{{ user.status }}</BaseBadge></td>
            <td class="px-10 py-6 text-right">
              <BaseButton variant="ghost" size="sm" class="opacity-0 group-hover:opacity-100 transition-opacity">
                <MoreHorizontal :size="16" />
              </BaseButton>
            </td>
          </tr>
        </tbody>
      </table>

      <BaseEmptyState v-else title="Aucun membre trouvé" description="Aucun membre ne correspond à vos critères de recherche." :icon="Users" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { Download, Plus, Search, MoreHorizontal, Users } from 'lucide-vue-next';
import { api } from '../../services/api';
import BaseButton from '../../components/ui/BaseButton.vue';
import BaseInput from '../../components/ui/BaseInput.vue';
import BaseSelect from '../../components/ui/BaseSelect.vue';
import BaseAvatar from '../../components/ui/BaseAvatar.vue';
import BaseBadge from '../../components/ui/BaseBadge.vue';
import BaseEmptyState from '../../components/ui/BaseEmptyState.vue';

const search = ref('');
const filterRole = ref('');
const loading = ref(true);
const users = ref([]);

const stats = ref([
  { label: 'Total membres', value: '—', trend: '+12%', trendColor: 'text-[var(--success)]' },
  { label: 'Actifs', value: '—', trend: '78%', trendColor: 'text-[var(--info)]' },
  { label: 'Nouveaux (30j)', value: '142', trend: '+8%', trendColor: 'text-[var(--success)]' },
  { label: 'Taux fidélité', value: '78.4%', trend: '+2.1%', trendColor: 'text-[var(--success)]' },
]);

const filteredUsers = computed(() => {
  return users.value.filter(u => {
    const matchSearch = !search.value || u.name.toLowerCase().includes(search.value.toLowerCase()) || u.email.toLowerCase().includes(search.value.toLowerCase());
    const matchRole = !filterRole.value || u.role === filterRole.value;
    return matchSearch && matchRole;
  });
});

onMounted(async () => {
  try {
    const data = await api.get('/admin/users');
    if (data) {
      users.value = data.data || data;
      stats.value[0].value = String(data.total || users.value.length);
      stats.value[1].value = String(users.value.filter(u => u.status === 'Actif').length);
    }
  } catch (err) { console.error('Users fetch error:', err); }
  finally { loading.value = false; }
});
</script>
