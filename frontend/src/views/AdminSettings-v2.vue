<template>
  <div class="max-w-[1000px] mx-auto space-y-8">
    <!-- Header -->
    <div class="pb-2">
      <h1 class="text-[28px] font-semibold text-[#E5E7EB]">Paramètres</h1>
      <p class="text-[15px] text-[#9CA3AF] mt-2">Configuration de la plateforme MiWa</p>
    </div>

    <!-- Settings Tabs -->
    <div class="flex items-center gap-2 border-b border-[rgba(255,255,255,0.06)]">
      <button
        v-for="tab in tabs"
        :key="tab.id"
        @click="activeTab = tab.id"
        class="px-5 py-4 text-[15px] font-medium transition-colors relative"
        :class="activeTab === tab.id ? 'text-[#2D9CDB]' : 'text-[#9CA3AF] hover:text-[#E5E7EB]'"
      >
        {{ tab.label }}
        <div
          v-if="activeTab === tab.id"
          class="absolute bottom-0 left-0 right-0 h-[2px] bg-[#2D9CDB]"
        ></div>
      </button>
    </div>

    <!-- General Settings -->
    <div v-if="activeTab === 'general'" class="space-y-8">
      <!-- Site Info -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <h3 class="text-[18px] font-semibold text-[#E5E7EB] mb-6">Informations du site</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Nom du site</label>
            <input
              v-model="settings.siteName"
              type="text"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            />
          </div>
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Email de contact</label>
            <input
              v-model="settings.contactEmail"
              type="email"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            />
          </div>
          <div class="md:col-span-2">
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Description</label>
            <textarea
              v-model="settings.description"
              rows="4"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors resize-none"
            ></textarea>
          </div>
        </div>
      </div>

      <!-- Localization -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <h3 class="text-[18px] font-semibold text-[#E5E7EB] mb-6">Localisation</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Langue par défaut</label>
            <select
              v-model="settings.language"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            >
              <option value="fr">Français</option>
              <option value="en">English</option>
            </select>
          </div>
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Fuseau horaire</label>
            <select
              v-model="settings.timezone"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            >
              <option value="Africa/Porto-Novo">Africa/Porto-Novo (GMT+1)</option>
              <option value="Europe/Paris">Europe/Paris (GMT+1)</option>
            </select>
          </div>
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Devise</label>
            <select
              v-model="settings.currency"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            >
              <option value="EUR">EUR (€)</option>
              <option value="XOF">XOF (FCFA)</option>
              <option value="USD">USD ($)</option>
            </select>
          </div>
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Format de date</label>
            <select
              v-model="settings.dateFormat"
              class="w-full bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            >
              <option value="DD/MM/YYYY">DD/MM/YYYY</option>
              <option value="MM/DD/YYYY">MM/DD/YYYY</option>
              <option value="YYYY-MM-DD">YYYY-MM-DD</option>
            </select>
          </div>
        </div>
      </div>
    </div>

    <!-- AI Settings -->
    <div v-if="activeTab === 'ai'" class="space-y-8">
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-8">
        <div class="flex items-center justify-between mb-8">
          <div>
            <h3 class="text-[18px] font-semibold text-[#E5E7EB]">Moteur MiWa Intelligence</h3>
            <p class="text-[14px] text-[#9CA3AF] mt-2">Configuration de l'algorithme de génération</p>
          </div>
          <div class="flex items-center gap-2 px-4 py-2 rounded-full bg-[#10B981]/10 border border-[#10B981]/20">
            <div class="w-2 h-2 rounded-full bg-[#10B981]"></div>
            <span class="text-[13px] font-medium text-[#10B981]">Opérationnel</span>
          </div>
        </div>

        <div class="space-y-8">
          <!-- Model Selection -->
          <div>
            <label class="block text-[14px] text-[#9CA3AF] mb-3">Modèle IA</label>
            <select
              v-model="settings.aiModel"
              class="w-full max-w-md bg-[#0B1220] border border-[rgba(255,255,255,0.06)] rounded-xl px-5 py-3 text-[15px] text-[#E5E7EB] focus:outline-none focus:border-[#2D9CDB]/50 transition-colors"
            >
              <option value="miwa-custom">MiWa-Custom-Model (Optimisé)</option>
              <option value="gpt-4">GPT-4 (Premium)</option>
              <option value="claude">Claude 3.5 Sonnet</option>
            </select>
          </div>

          <!-- Creativity Slider -->
          <div>
            <div class="flex items-center justify-between mb-3">
              <label class="text-[14px] text-[#9CA3AF]">Créativité / Agressivité</label>
              <span class="text-[14px] text-[#E5E7EB] font-medium">{{ settings.creativity }}%</span>
            </div>
            <input
              v-model="settings.creativity"
              type="range"
              min="0"
              max="100"
              class="w-full h-2.5 bg-white/[0.06] rounded-lg appearance-none cursor-pointer accent-[#2D9CDB]"
            />
            <div class="flex justify-between mt-2">
              <span class="text-[12px] text-[#64748B]">Conservateur</span>
              <span class="text-[12px] text-[#64748B]">Agressif</span>
            </div>
          </div>

          <!-- Toggles -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <label class="flex items-center justify-between p-5 rounded-xl bg-white/[0.02] cursor-pointer group">
              <div>
                <p class="text-[15px] text-[#E5E7EB] font-medium">Optimisation automatique</p>
                <p class="text-[13px] text-[#9CA3AF] mt-1">Améliorer les itinéraires avec les retours</p>
              </div>
              <div
                class="w-11 h-6 rounded-full transition-colors relative cursor-pointer"
                :class="settings.autoOptimize ? 'bg-[#2D9CDB]' : 'bg-white/10'"
                @click.stop="settings.autoOptimize = !settings.autoOptimize"
              >
                <div
                  class="absolute top-1 w-4 h-4 rounded-full bg-white transition-all"
                  :class="settings.autoOptimize ? 'translate-x-6' : 'translate-x-1'"
                ></div>
              </div>
            </label>

            <label class="flex items-center justify-between p-5 rounded-xl bg-white/[0.02] cursor-pointer group">
              <div>
                <p class="text-[15px] text-[#E5E7EB] font-medium">Mode éco-responsable</p>
                <p class="text-[13px] text-[#9CA3AF] mt-1">Privilégier options durables</p>
              </div>
              <div
                class="w-11 h-6 rounded-full transition-colors relative cursor-pointer"
                :class="settings.ecoMode ? 'bg-[#10B981]' : 'bg-white/10'"
                @click.stop="settings.ecoMode = !settings.ecoMode"
              >
                <div
                  class="absolute top-1 w-4 h-4 rounded-full bg-white transition-all"
                  :class="settings.ecoMode ? 'translate-x-6' : 'translate-x-1'"
                ></div>
              </div>
            </label>
          </div>
        </div>
      </div>

      <!-- Cache Section -->
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-4">Maintenance</h3>
        <div class="flex items-center justify-between p-4 rounded-lg bg-red-500/5 border border-red-500/10">
          <div>
            <p class="text-[14px] text-[#E5E7EB] font-medium">Purger les caches</p>
            <p class="text-[12px] text-red-400 mt-0.5">Réinitialiser les calculs IA et statistiques</p>
          </div>
          <button class="px-4 py-2 rounded-lg bg-red-500/10 text-red-400 hover:bg-red-500/20 transition-colors text-[13px] font-medium">
            Purger maintenant
          </button>
        </div>
      </div>
    </div>

    <!-- Notifications -->
    <div v-if="activeTab === 'notifications'" class="space-y-6">
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-4">Notifications email</h3>
        <div class="space-y-4">
          <label 
            v-for="notif in notifications" 
            :key="notif.id"
            class="flex items-center justify-between p-4 rounded-lg bg-white/[0.02] cursor-pointer hover:bg-white/[0.04] transition-colors"
          >
            <div>
              <p class="text-[14px] text-[#E5E7EB] font-medium">{{ notif.label }}</p>
              <p class="text-[12px] text-[#9CA3AF] mt-0.5">{{ notif.description }}</p>
            </div>
            <div
              class="w-11 h-6 rounded-full transition-colors relative cursor-pointer"
              :class="notif.enabled ? 'bg-[#2D9CDB]' : 'bg-white/10'"
              @click.stop="notif.enabled = !notif.enabled"
            >
              <div
                class="absolute top-1 w-4 h-4 rounded-full bg-white transition-all"
                :class="notif.enabled ? 'translate-x-6' : 'translate-x-1'"
              ></div>
            </div>
          </label>
        </div>
      </div>
    </div>

    <!-- Security -->
    <div v-if="activeTab === 'security'" class="space-y-6">
      <div class="bg-[#0F172A] rounded-xl border border-[rgba(255,255,255,0.06)] p-6">
        <h3 class="text-[16px] font-semibold text-[#E5E7EB] mb-4">Sécurité</h3>
        <div class="space-y-4">
          <div class="flex items-center justify-between p-4 rounded-lg bg-white/[0.02]">
            <div>
              <p class="text-[14px] text-[#E5E7EB] font-medium">Authentification à deux facteurs</p>
              <p class="text-[12px] text-[#9CA3AF] mt-0.5">Sécuriser l'accès admin avec 2FA</p>
            </div>
            <button class="px-4 py-2 rounded-lg bg-[#2D9CDB] text-white text-[13px] font-medium hover:bg-[#2D9CDB]/90 transition-colors">
              Activer
            </button>
          </div>

          <div class="flex items-center justify-between p-4 rounded-lg bg-white/[0.02]">
            <div>
              <p class="text-[14px] text-[#E5E7EB] font-medium">Sessions actives</p>
              <p class="text-[12px] text-[#9CA3AF] mt-0.5">3 appareils connectés</p>
            </div>
            <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] text-[13px] font-medium transition-colors">
              Gérer
            </button>
          </div>

          <div class="flex items-center justify-between p-4 rounded-lg bg-white/[0.02]">
            <div>
              <p class="text-[14px] text-[#E5E7EB] font-medium">Changer le mot de passe</p>
              <p class="text-[12px] text-[#9CA3AF] mt-0.5">Dernière modification il y a 3 mois</p>
            </div>
            <button class="px-4 py-2 rounded-lg border border-[rgba(255,255,255,0.06)] text-[#9CA3AF] hover:text-[#E5E7EB] text-[13px] font-medium transition-colors">
              Modifier
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Save Button -->
    <div class="flex items-center justify-end gap-4 pt-4 border-t border-[rgba(255,255,255,0.06)]">
      <button class="px-4 py-2.5 rounded-lg text-[#9CA3AF] hover:text-[#E5E7EB] text-[14px] font-medium transition-colors">
        Annuler
      </button>
      <button 
        @click="saveSettings"
        class="px-6 py-2.5 rounded-lg bg-[#2D9CDB] text-white text-[14px] font-medium hover:bg-[#2D9CDB]/90 transition-colors flex items-center gap-2"
        :disabled="saving"
      >
        <Save v-if="!saving" :size="16" />
        <span v-if="!saving">Sauvegarder</span>
        <span v-else>Sauvegarde...</span>
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { Save } from 'lucide-vue-next';

const activeTab = ref('general');
const saving = ref(false);

const tabs = [
  { id: 'general', label: 'Général' },
  { id: 'ai', label: 'Intelligence IA' },
  { id: 'notifications', label: 'Notifications' },
  { id: 'security', label: 'Sécurité' },
];

const settings = ref({
  siteName: 'MiWa - Voyage au Bénin',
  contactEmail: 'contact@miwa.travel',
  description: 'Plateforme de voyage intelligente pour découvrir le Bénin',
  language: 'fr',
  timezone: 'Africa/Porto-Novo',
  currency: 'EUR',
  dateFormat: 'DD/MM/YYYY',
  aiModel: 'miwa-custom',
  creativity: 75,
  autoOptimize: true,
  ecoMode: false,
});

const notifications = ref([
  { id: 1, label: 'Nouvelles réservations', description: 'Recevoir une alerte pour chaque réservation', enabled: true },
  { id: 2, label: 'Nouveaux avis', description: 'Être notifié des nouveaux commentaires', enabled: true },
  { id: 3, label: 'Rapports hebdomadaires', description: 'Résumé des performances par email', enabled: false },
  { id: 4, label: 'Alertes système', description: 'Notifications de maintenance ou incidents', enabled: true },
]);

const saveSettings = () => {
  saving.value = true;
  setTimeout(() => {
    saving.value = false;
    // Show success toast (would integrate with toast system)
  }, 1000);
};
</script>
