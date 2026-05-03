<template>
  <div class="max-w-[1400px] ml-10 mr-8 flex flex-col gap-10 pb-12">
    <div><h1 class="text-[26px] font-semibold text-[var(--neutral-200)]">Paramètres</h1><p class="text-sm text-[var(--neutral-500)] mt-1">Configuration de la plateforme MiWa</p></div>

    <div class="flex items-center gap-1 border-b border-[var(--border-default)]">
      <button v-for="tab in tabs" :key="tab.id" @click="activeTab = tab.id" class="px-5 py-3.5 text-sm font-medium transition-colors relative" :class="activeTab === tab.id ? 'text-[var(--miwa-400)]' : 'text-[var(--neutral-500)] hover:text-[var(--neutral-200)]'">
        {{ tab.label }}
        <div v-if="activeTab === tab.id" class="absolute bottom-0 left-0 right-0 h-[2px] bg-[var(--miwa-500)]" />
      </button>
    </div>

    <!-- Onglet: Général -->
    <div v-if="activeTab === 'general'" class="flex flex-col gap-8">
      <BaseCard title="Informations du site">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <BaseInput v-model="settings.siteName" label="Nom du site" />
          <BaseInput v-model="settings.contactEmail" label="Email de contact" type="email" />
          <div class="md:col-span-2">
            <label class="block text-sm text-[var(--neutral-400)] font-medium mb-2">Description</label>
            <textarea v-model="settings.description" rows="3" class="w-full bg-[var(--surface-base)] border border-[var(--border-default)] rounded-lg px-4 py-3 text-sm text-[var(--neutral-200)] focus:outline-none focus:border-[var(--border-focus)] transition-all resize-none" />
          </div>
        </div>
      </BaseCard>
      <BaseCard title="Localisation">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <BaseSelect v-model="settings.language" label="Langue"><option value="fr">Français</option><option value="en">English</option></BaseSelect>
          <BaseSelect v-model="settings.timezone" label="Fuseau horaire"><option value="Africa/Porto-Novo">Africa/Porto-Novo (GMT+1)</option><option value="Europe/Paris">Europe/Paris</option></BaseSelect>
          <BaseSelect v-model="settings.currency" label="Devise"><option value="EUR">EUR (€)</option><option value="XOF">XOF (FCFA)</option></BaseSelect>
          <BaseSelect v-model="settings.dateFormat" label="Format date"><option value="DD/MM/YYYY">DD/MM/YYYY</option><option value="YYYY-MM-DD">YYYY-MM-DD</option></BaseSelect>
        </div>
      </BaseCard>
    </div>

    <!-- Onglet: IA -->
    <div v-if="activeTab === 'ai'" class="flex flex-col gap-8">
      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <div class="flex flex-col gap-6">
          <BaseSelect v-model="settings.aiModel" label="Modèle IA" class="max-w-md"><option value="miwa-custom">MiWa-Custom (Optimisé)</option><option value="gpt-4">GPT-4</option><option value="claude">Claude 3.5</option></BaseSelect>
          <div>
            <div class="flex justify-between mb-2"><label class="text-sm text-[var(--neutral-400)]">Créativité</label><span class="text-sm text-[var(--neutral-200)]">{{ settings.creativity }}%</span></div>
            <input v-model="settings.creativity" type="range" min="0" max="100" class="w-full h-2 bg-[rgba(255,255,255,0.06)] rounded-lg appearance-none cursor-pointer accent-[var(--miwa-500)]" />
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
              <div><p class="text-sm text-[var(--neutral-200)]">Optimisation auto</p><p class="text-[12px] text-[var(--neutral-500)] mt-0.5">Améliorer avec les retours</p></div>
              <BaseToggle v-model="settings.autoOptimize" />
            </div>
            <div class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
              <div><p class="text-sm text-[var(--neutral-200)]">Mode éco</p><p class="text-[12px] text-[var(--neutral-500)] mt-0.5">Options durables</p></div>
              <BaseToggle v-model="settings.ecoMode" />
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Onglet: Notifications -->
    <div v-if="activeTab === 'notifications'" class="flex flex-col gap-6">
      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <div class="flex flex-col gap-3">
          <div v-for="n in notifications" :key="n.id" class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)] hover:bg-[rgba(255,255,255,0.04)] transition-colors">
            <div><p class="text-sm text-[var(--neutral-200)]">{{ n.label }}</p><p class="text-[12px] text-[var(--neutral-500)] mt-0.5">{{ n.desc }}</p></div>
            <BaseToggle v-model="n.enabled" />
          </div>
        </div>
      </div>
    </div>

    <!-- Onglet: Sécurité -->
    <div v-if="activeTab === 'security'" class="flex flex-col gap-6">
      <div class="bg-[var(--surface-raised)] rounded-lg border border-[var(--border-default)] p-8">
        <div class="flex flex-col gap-3">
          <div class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
            <div><p class="text-sm text-[var(--neutral-200)]">Authentification 2FA</p><p class="text-[12px] text-[var(--neutral-500)]">Sécuriser l'accès admin</p></div>
            <BaseButton variant="primary" size="sm">Activer</BaseButton>
          </div>
          <div class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
            <div><p class="text-sm text-[var(--neutral-200)]">Sessions actives</p><p class="text-[12px] text-[var(--neutral-500)]">3 appareils connectés</p></div>
            <BaseButton variant="secondary" size="sm">Gérer</BaseButton>
          </div>
          <div class="flex items-center justify-between p-4 rounded-lg bg-[rgba(255,255,255,0.02)]">
            <div><p class="text-sm text-[var(--neutral-200)]">Mot de passe</p><p class="text-[12px] text-[var(--neutral-500)]">Modifié il y a 3 mois</p></div>
            <BaseButton variant="secondary" size="sm">Modifier</BaseButton>
          </div>
        </div>
      </div>
    </div>

    <div class="flex justify-end gap-3 pt-4 border-t border-[var(--border-default)]">
      <BaseButton variant="secondary">Annuler</BaseButton>
      <BaseButton variant="primary" :loading="saving" @click="save"><template #icon-left><Save :size="16" /></template>Sauvegarder</BaseButton>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { Save } from 'lucide-vue-next';
import { useToast } from '../../composables/useToast';
import BaseCard from '../../components/ui/BaseCard.vue';
import BaseInput from '../../components/ui/BaseInput.vue';
import BaseSelect from '../../components/ui/BaseSelect.vue';
import BaseButton from '../../components/ui/BaseButton.vue';
import BaseToggle from '../../components/ui/BaseToggle.vue';

const { success } = useToast();
const activeTab = ref('general');
const saving = ref(false);
const tabs = [{ id: 'general', label: 'Général' }, { id: 'ai', label: 'Intelligence IA' }, { id: 'notifications', label: 'Notifications' }, { id: 'security', label: 'Sécurité' }];

const settings = ref({
  siteName: 'MiWa - Voyage au Bénin', contactEmail: 'contact@miwa.travel',
  description: 'Plateforme de voyage intelligente pour découvrir le Bénin',
  language: 'fr', timezone: 'Africa/Porto-Novo', currency: 'EUR', dateFormat: 'DD/MM/YYYY',
  aiModel: 'miwa-custom', creativity: 75, autoOptimize: true, ecoMode: false,
});

const notifications = ref([
  { id: 1, label: 'Nouvelles réservations', desc: 'Alerte pour chaque réservation', enabled: true },
  { id: 2, label: 'Nouveaux avis', desc: 'Notifié des commentaires', enabled: true },
  { id: 3, label: 'Rapports hebdo', desc: 'Résumé par email', enabled: false },
  { id: 4, label: 'Alertes système', desc: 'Maintenance ou incidents', enabled: true },
]);

const save = () => { saving.value = true; setTimeout(() => { saving.value = false; success('Paramètres sauvegardés', { description: 'Les modifications ont été appliquées.' }); }, 1000); };
</script>
