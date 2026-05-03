<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <div class="mb-2">
      <h1 class="text-[28px] font-semibold text-[var(--neutral-200)] mb-2">Avis clients</h1>
      <p class="text-[15px] text-[var(--neutral-500)] mt-2">Retours et évaluations des voyageurs</p>
    </div>

    <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] overflow-hidden">
      <div v-if="loading" class="p-10"><BaseSkeleton :lines="5" /></div>
      <table v-else-if="reviews.length" class="w-full">
        <thead><tr class="border-b border-[var(--border-default)]">
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Utilisateur</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Note</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Commentaire</th>
          <th class="px-10 py-5 text-left text-[12px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">Date</th>
        </tr></thead>
        <tbody class="divide-y divide-[var(--border-default)]">
          <tr v-for="r in reviews" :key="r.id" class="hover:bg-[rgba(255,255,255,0.02)] transition-colors">
            <td class="px-10 py-6"><div class="flex items-center gap-4"><BaseAvatar :name="r.user" size="sm" /><span class="text-sm text-[var(--neutral-200)]">{{ r.user }}</span></div></td>
            <td class="px-10 py-6"><div class="flex gap-1"><Star v-for="n in 5" :key="n" :size="14" :class="n <= r.rating ? 'text-[var(--warning)] fill-[var(--warning)]' : 'text-[var(--neutral-700)]'" /></div></td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-400)] max-w-md truncate">{{ r.comment || '—' }}</td>
            <td class="px-10 py-6 text-sm text-[var(--neutral-500)]">{{ r.date }}</td>
          </tr>
        </tbody>
      </table>
      <BaseEmptyState v-else title="Aucun avis" description="Aucun avis client pour le moment." />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { Star } from 'lucide-vue-next';
import { api } from '../../services/api';
import BaseAvatar from '../../components/ui/BaseAvatar.vue';
import BaseSkeleton from '../../components/ui/BaseSkeleton.vue';
import BaseEmptyState from '../../components/ui/BaseEmptyState.vue';

const loading = ref(true);
const reviews = ref([]);

onMounted(async () => {
  try {
    const data = await api.get('/admin/reviews');
    if (data) reviews.value = data.data || data;
  } catch { reviews.value = [{ id: 1, user: 'Marie D.', rating: 5, comment: 'Expérience incroyable !', date: 'Il y a 2j' }]; }
  finally { loading.value = false; }
});
</script>
