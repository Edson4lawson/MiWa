<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <div class="mb-2">
      <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Réservations</h1>
      <p class="text-[15px] text-[var(--neutral-500)] mt-2">Suivi des réservations voyageurs</p>
    </div>

    <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
      <table class="w-full">
        <thead><tr class="border-b border-[var(--border-default)]">
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Client</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Destination</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Dates</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Montant</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Statut</th>
        </tr></thead>
        <tbody class="divide-y divide-[var(--border-default)]">
          <tr v-for="r in reservations" :key="r.id" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors">
            <td class="px-10 py-6"><div class="flex items-center gap-4"><BaseAvatar :name="r.client" size="sm" /><span class="text-sm text-[var(--neutral-200)]">{{ r.client }}</span></div></td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-200)]">{{ r.destination }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)]">{{ r.dates }}</td>
            <td class="px-10 py-6 text-sm font-medium text-[var(--neutral-200)]">{{ r.amount }}</td>
            <td class="px-10 py-6"><BaseBadge :variant="r.status === 'Confirmé' ? 'success' : r.status === 'En attente' ? 'warning' : 'error'" :dot="true">{{ r.status }}</BaseBadge></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import BaseAvatar from '../../components/ui/BaseAvatar.vue';
import BaseBadge from '../../components/ui/BaseBadge.vue';

const reservations = ref([
  { id: 1, client: 'Marie Dupont', destination: 'Cotonou', dates: '15-22 Mai', amount: '€1,450', status: 'Confirmé' },
  { id: 2, client: 'Jean Martin', destination: 'Ouidah', dates: '20-25 Mai', amount: '€890', status: 'En attente' },
  { id: 3, client: 'Sophie Leroy', destination: 'Porto-Novo', dates: '1-5 Juin', amount: '€650', status: 'Confirmé' },
  { id: 4, client: 'Pierre Durand', destination: 'Grand-Popo', dates: '10-13 Juin', amount: '€520', status: 'Annulé' },
]);
</script>
