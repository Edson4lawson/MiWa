<template>
  <div class="max-w-[1400px] mx-auto space-y-8">
    <!-- Header -->
    <div class="flex items-center justify-between pb-2">
      <div>
        <h1 class="text-[28px] font-semibold text-[#E5E7EB]">Itinéraires IA</h1>
        <p class="text-[15px] text-[#9CA3AF] mt-2">Gestion des circuits générés par intelligence artificielle</p>
      </div>
      <div class="flex items-center gap-4">
        <button class="px-5 py-2.5 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] hover:bg-white/5 transition-colors text-[14px]">
          Exporter CSV
        </button>
        <button class="px-5 py-2.5 rounded-lg bg-[#2D9CDB] text-white hover:bg-[#2D9CDB]/90 transition-colors text-[14px] font-medium flex items-center gap-2.5">
          <Plus :size="18" />
          Nouvel itinéraire
        </button>
      </div>
    </div>

    <!-- Stats Row -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <p class="text-[13px] text-[#9CA3AF] uppercase tracking-wider">Total générés</p>
        <p class="text-[28px] font-semibold text-[#E5E7EB] mt-3">1,429</p>
        <p class="text-[13px] text-[#10B981] mt-2">+128 ce mois</p>
      </div>
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <p class="text-[13px] text-[#9CA3AF] uppercase tracking-wider">En cours</p>
        <p class="text-[28px] font-semibold text-[#E5E7EB] mt-3">342</p>
        <p class="text-[13px] text-[#2D9CDB] mt-2">24% du total</p>
      </div>
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <p class="text-[13px] text-[#9CA3AF] uppercase tracking-wider">Complétés</p>
        <p class="text-[28px] font-semibold text-[#E5E7EB] mt-3">987</p>
        <p class="text-[13px] text-[#10B981] mt-2">69% du total</p>
      </div>
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <p class="text-[13px] text-[#9CA3AF] uppercase tracking-wider">Satisfaction</p>
        <p class="text-[28px] font-semibold text-[#E5E7EB] mt-3">4.8/5</p>
        <p class="text-[13px] text-[#10B981] mt-2">+0.2 vs mois dernier</p>
      </div>
    </div>

    <!-- Filters -->
    <div class="flex items-center gap-5">
      <div class="relative flex-1 max-w-md">
        <Search :size="18" class="absolute left-4 top-1/2 -translate-y-1/2 text-[#64748B]" />
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Rechercher un itinéraire..."
          class="w-full bg-[#0F172A] border border-[rgba(255,255,255,0.06)] rounded-xl pl-12 pr-4 py-3 text-[15px] text-[#E5E7EB] placeholder-[#64748B] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
        />
      </div>
      <select
        v-model="filterStatus"
        class="bg-[#0F172A] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50"
      >
        <option value="">Tous les statuts</option>
        <option value="active">En cours</option>
        <option value="completed">Complété</option>
        <option value="cancelled">Annulé</option>
      </select>
      <select
        v-model="filterDestination"
        class="bg-[#0F172A] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50"
      >
        <option value="">Toutes destinations</option>
        <option value="cotonou">Cotonou</option>
        <option value="ouidah">Ouidah</option>
        <option value="porto-novo">Porto-Novo</option>
        <option value="abomey">Abomey</option>
      </select>
    </div>

    <!-- Itineraries Grid -->
    <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] overflow-hidden">
      <table class="w-full">
        <thead>
          <tr class="border-b border-[rgba(255,255,255,0.06)]">
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">ID</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Client</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Destination</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Durée</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Budget</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Statut</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Date</th>
            <th class="px-8 py-5 text-left text-[13px] font-medium text-[#9CA3AF] uppercase tracking-wider">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-[rgba(255,255,255,0.06)]">
          <tr
            v-for="item in filteredItineraries"
            :key="item.id"
            class="hover:bg-white/[0.02] transition-colors"
          >
            <td class="px-8 py-5">
              <span class="text-[14px] font-mono text-[#64748B]">#{{ item.id }}</span>
            </td>
            <td class="px-8 py-5">
              <div class="flex items-center gap-4">
                <div class="w-10 h-10 rounded-xl bg-[#2D9CDB]/10 flex items-center justify-center">
                  <span class="text-[14px] font-semibold text-[#2D9CDB]">{{ item.client.charAt(0) }}</span>
                </div>
                <span class="text-[15px] text-[#E5E7EB]">{{ item.client }}</span>
              </div>
            </td>
            <td class="px-8 py-5">
              <span class="text-[15px] text-[#E5E7EB]">{{ item.destination }}</span>
            </td>
            <td class="px-8 py-5">
              <span class="text-[15px] text-[#9CA3AF]">{{ item.duration }} jours</span>
            </td>
            <td class="px-8 py-5">
              <span class="text-[15px] text-[#E5E7EB]">{{ item.budget }}</span>
            </td>
            <td class="px-8 py-5">
              <span
                class="inline-flex px-3 py-1.5 rounded-full text-[13px] font-medium"
                :class="getStatusClass(item.status)"
              >
                {{ getStatusLabel(item.status) }}
              </span>
            </td>
            <td class="px-8 py-5">
              <span class="text-[15px] text-[#9CA3AF]">{{ item.date }}</span>
            </td>
            <td class="px-8 py-5">
              <div class="flex items-center gap-3">
                <button class="p-2 rounded-lg hover:bg-white/5 text-[#9CA3AF] hover:text-[#E5E7EB] transition-colors">
                  <Eye :size="18" />
                </button>
                <button class="p-2 rounded-lg hover:bg-white/5 text-[#9CA3AF] hover:text-[#E5E7EB] transition-colors">
                  <Download :size="18" />
                </button>
                <button class="p-2 rounded-lg hover:bg-red-500/10 text-[#9CA3AF] hover:text-red-400 transition-colors">
                  <Trash2 :size="18" />
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      
      <!-- Pagination -->
      <div class="px-8 py-5 border-t border-[rgba(255,255,255,0.06)] flex items-center justify-between">
        <span class="text-[14px] text-[#9CA3AF]">Affichage de 1-10 sur 1,429 résultats</span>
        <div class="flex items-center gap-3">
          <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] hover:bg-white/5 transition-colors text-[14px] disabled:opacity-50" disabled>
            Précédent
          </button>
          <button class="px-4 py-2 rounded-lg bg-[#2D9CDB] text-white text-[14px] font-medium">
            1
          </button>
          <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] hover:bg-white/5 transition-colors text-[14px]">
            2
          </button>
          <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] hover:bg-white/5 transition-colors text-[14px]">
            3
          </button>
          <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] hover:bg-white/5 transition-colors text-[14px]">
            Suivant
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { Plus, Search, Eye, Download, Trash2 } from 'lucide-vue-next';

const searchQuery = ref('');
const filterStatus = ref('');
const filterDestination = ref('');

const itineraries = ref([
  { id: '1429', client: 'Marie Dupont', destination: 'Cotonou', duration: 7, budget: '€1,450', status: 'active', date: '30 Avr 2025' },
  { id: '1428', client: 'Jean Martin', destination: 'Ouidah', duration: 5, budget: '€890', status: 'completed', date: '29 Avr 2025' },
  { id: '1427', client: 'Sophie Leroy', destination: 'Porto-Novo', duration: 4, budget: '€650', status: 'active', date: '28 Avr 2025' },
  { id: '1426', client: 'Pierre Durand', destination: 'Grand-Popo', duration: 3, budget: '€520', status: 'cancelled', date: '27 Avr 2025' },
  { id: '1425', client: 'Claire Bernard', destination: 'Abomey', duration: 6, budget: '€1,200', status: 'completed', date: '26 Avr 2025' },
  { id: '1424', client: 'Thomas Petit', destination: 'Cotonou', duration: 5, budget: '€980', status: 'active', date: '25 Avr 2025' },
  { id: '1423', client: 'Emma Richard', destination: 'Ouidah', duration: 4, budget: '€720', status: 'completed', date: '24 Avr 2025' },
  { id: '1422', client: 'Lucas Moreau', destination: 'Porto-Novo', duration: 3, budget: '€480', status: 'active', date: '23 Avr 2025' },
  { id: '1421', client: 'Camille Simon', destination: 'Cotonou', duration: 7, budget: '€1,680', status: 'completed', date: '22 Avr 2025' },
  { id: '1420', client: 'Antoine Laurent', destination: 'Abomey', duration: 5, budget: '€950', status: 'active', date: '21 Avr 2025' },
]);

const filteredItineraries = computed(() => {
  return itineraries.value.filter(item => {
    const matchesSearch = item.client.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
                         item.destination.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
                         item.id.includes(searchQuery.value);
    const matchesStatus = !filterStatus.value || item.status === filterStatus.value;
    const matchesDestination = !filterDestination.value || 
                              item.destination.toLowerCase().includes(filterDestination.value);
    return matchesSearch && matchesStatus && matchesDestination;
  });
});

const getStatusClass = (status) => {
  const classes = {
    'active': 'bg-[#2D9CDB]/10 text-[#2D9CDB]',
    'completed': 'bg-[#10B981]/10 text-[#10B981]',
    'cancelled': 'bg-red-500/10 text-red-400',
  };
  return classes[status] || 'bg-white/10 text-white';
};

const getStatusLabel = (status) => {
  const labels = {
    'active': 'En cours',
    'completed': 'Complété',
    'cancelled': 'Annulé',
  };
  return labels[status] || status;
};
</script>
