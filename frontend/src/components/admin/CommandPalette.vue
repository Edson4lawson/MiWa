<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="modelValue" class="fixed inset-0 z-[150] flex items-start justify-center pt-[15vh]" @click.self="close">
        <!-- Backdrop -->
        <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" />

        <!-- Panel -->
        <div
          class="relative bg-[var(--surface-overlay)] border border-[var(--border-default)] rounded-xl shadow-2xl w-full max-w-lg overflow-hidden"
          style="animation: slideDown 0.15s ease"
        >
          <!-- Search Input -->
          <div class="flex items-center gap-3 px-5 border-b border-[var(--border-default)]">
            <Search :size="18" class="text-[var(--neutral-500)] shrink-0" />
            <input
              ref="searchInput"
              v-model="query"
              type="text"
              placeholder="Rechercher pages, utilisateurs, actions..."
              class="flex-1 h-14 bg-transparent text-[15px] text-[var(--neutral-200)] placeholder-[var(--neutral-600)] outline-none"
              @keydown.escape="close"
              @keydown.down.prevent="moveDown"
              @keydown.up.prevent="moveUp"
              @keydown.enter.prevent="selectCurrent"
            />
            <kbd class="text-[11px] text-[var(--neutral-600)] bg-[var(--surface-base)] px-1.5 py-0.5 rounded border border-[var(--border-default)]">ESC</kbd>
          </div>

          <!-- Results -->
          <div class="max-h-[320px] overflow-y-auto py-2">
            <div v-if="filteredItems.length === 0" class="px-5 py-8 text-center text-sm text-[var(--neutral-500)]">
              Aucun résultat pour "{{ query }}"
            </div>

            <div v-for="(group, gIdx) in groupedResults" :key="group.label" class="mb-1">
              <div class="px-5 py-2 text-[11px] font-medium text-[var(--neutral-500)] uppercase tracking-wider">{{ group.label }}</div>
              <button
                v-for="(item, iIdx) in group.items"
                :key="item.id"
                @click="executeItem(item)"
                class="w-full flex items-center gap-3 px-5 py-2.5 text-sm text-[var(--neutral-300)] hover:bg-[rgba(255,255,255,0.04)] transition-colors"
                :class="{ 'bg-[rgba(255,255,255,0.04)]': isSelected(gIdx, iIdx) }"
              >
                <component :is="item.icon" :size="16" class="text-[var(--neutral-500)] shrink-0" />
                <span class="flex-1 text-left">{{ item.label }}</span>
                <span v-if="item.shortcut" class="text-[11px] text-[var(--neutral-600)]">{{ item.shortcut }}</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, nextTick } from 'vue';
import { useRouter } from 'vue-router';
import { Search, Layout, Users, Sparkles, CalendarDays, MessageSquare, BarChart3, Settings, Plus, FileText } from 'lucide-vue-next';

const props = defineProps({ modelValue: Boolean });
const emit = defineEmits(['update:modelValue']);

const router = useRouter();
const query = ref('');
const searchInput = ref(null);
const selectedIndex = ref(0);

const close = () => { emit('update:modelValue', false); query.value = ''; selectedIndex.value = 0; };

const allItems = [
  { id: 'nav-dashboard', label: 'Tableau de bord', icon: Layout, group: 'Navigation', action: () => router.push('/admin/dashboard') },
  { id: 'nav-itineraries', label: 'Itinéraires IA', icon: Sparkles, group: 'Navigation', action: () => router.push('/admin/itineraries') },
  { id: 'nav-users', label: 'Membres', icon: Users, group: 'Navigation', action: () => router.push('/admin/users') },
  { id: 'nav-reservations', label: 'Réservations', icon: CalendarDays, group: 'Navigation', action: () => router.push('/admin/reservations') },
  { id: 'nav-reviews', label: 'Avis', icon: MessageSquare, group: 'Navigation', action: () => router.push('/admin/reviews') },
  { id: 'nav-analytics', label: 'Analytiques', icon: BarChart3, group: 'Navigation', action: () => router.push('/admin/analytics') },
  { id: 'nav-settings', label: 'Paramètres', icon: Settings, group: 'Navigation', action: () => router.push('/admin/settings') },
  { id: 'act-new-itinerary', label: 'Nouvel itinéraire', icon: Plus, group: 'Actions', action: () => router.push('/admin/itineraries') },
  { id: 'act-export', label: 'Exporter rapport', icon: FileText, group: 'Actions', action: () => {} },
];

const filteredItems = computed(() => {
  if (!query.value) return allItems;
  const q = query.value.toLowerCase();
  return allItems.filter(i => i.label.toLowerCase().includes(q));
});

const groupedResults = computed(() => {
  const groups = {};
  filteredItems.value.forEach(item => {
    if (!groups[item.group]) groups[item.group] = { label: item.group, items: [] };
    groups[item.group].items.push(item);
  });
  return Object.values(groups);
});

const isSelected = (gIdx, iIdx) => {
  let count = 0;
  for (let g = 0; g < groupedResults.value.length; g++) {
    for (let i = 0; i < groupedResults.value[g].items.length; i++) {
      if (g === gIdx && i === iIdx) return count === selectedIndex.value;
      count++;
    }
  }
  return false;
};

const moveDown = () => { selectedIndex.value = Math.min(selectedIndex.value + 1, filteredItems.value.length - 1); };
const moveUp = () => { selectedIndex.value = Math.max(selectedIndex.value - 1, 0); };
const selectCurrent = () => {
  const item = filteredItems.value[selectedIndex.value];
  if (item) executeItem(item);
};

const executeItem = (item) => { item.action(); close(); };

watch(() => props.modelValue, (val) => {
  if (val) nextTick(() => searchInput.value?.focus());
});
watch(query, () => { selectedIndex.value = 0; });
</script>

<style>
@keyframes slideDown {
  from { opacity: 0; transform: translateY(-8px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
