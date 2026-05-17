<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Paramètres</div>
        <h1 class="page-title">Paramètres</h1>
        <p class="page-sub">Configuration de la plateforme MiWa</p>
      </div>
      <div class="header-actions">
        <button class="btn-secondary">Annuler</button>
        <button class="btn-primary" :disabled="saving" @click="save">
          <Save :size="15"/>{{ saving ? 'Sauvegarde...' : 'Sauvegarder' }}
        </button>
      </div>
    </div>

    <!-- Tabs -->
    <div class="tabs-bar">
      <button v-for="tab in tabs" :key="tab.id" @click="activeTab=tab.id"
        class="tab-btn" :class="{active: activeTab===tab.id}">
        <component :is="tab.icon" :size="15"/>
        {{ tab.label }}
        <div v-if="activeTab===tab.id" class="tab-indicator"/>
      </button>
    </div>

    <!-- General -->
    <div v-if="activeTab==='general'" class="settings-content">
      <div class="settings-card">
        <div class="settings-card-header">
          <Globe :size="18" class="settings-icon"/>
          <div>
            <h3 class="settings-card-title">Informations du site</h3>
            <p class="settings-card-sub">Identité et contact de la plateforme</p>
          </div>
        </div>
        <div class="form-grid">
          <div class="form-group">
            <label>Nom du site</label>
            <input v-model="settings.siteName" class="form-input" type="text"/>
          </div>
          <div class="form-group">
            <label>Email de contact</label>
            <input v-model="settings.contactEmail" class="form-input" type="email"/>
          </div>
          <div class="form-group full-width">
            <label>Description</label>
            <textarea v-model="settings.description" rows="3" class="form-input form-textarea"/>
          </div>
        </div>
      </div>

      <div class="settings-card">
        <div class="settings-card-header">
          <Languages :size="18" class="settings-icon"/>
          <div>
            <h3 class="settings-card-title">Localisation</h3>
            <p class="settings-card-sub">Langue, fuseau horaire et devise</p>
          </div>
        </div>
        <div class="form-grid">
          <div class="form-group">
            <label>Langue</label>
            <select v-model="settings.language" class="form-input">
              <option value="fr">Français</option>
              <option value="en">English</option>
            </select>
          </div>
          <div class="form-group">
            <label>Fuseau horaire</label>
            <select v-model="settings.timezone" class="form-input">
              <option value="Africa/Porto-Novo">Africa/Porto-Novo (GMT+1)</option>
              <option value="Europe/Paris">Europe/Paris</option>
            </select>
          </div>
          <div class="form-group">
            <label>Devise</label>
            <select v-model="settings.currency" class="form-input">
              <option value="EUR">EUR (€)</option>
              <option value="XOF">XOF (FCFA)</option>
            </select>
          </div>
          <div class="form-group">
            <label>Format date</label>
            <select v-model="settings.dateFormat" class="form-input">
              <option value="DD/MM/YYYY">DD/MM/YYYY</option>
              <option value="YYYY-MM-DD">YYYY-MM-DD</option>
            </select>
          </div>
        </div>
      </div>
    </div>

    <!-- AI Settings -->
    <div v-if="activeTab==='ai'" class="settings-content">
      <div class="settings-card">
        <div class="settings-card-header">
          <Sparkles :size="18" class="settings-icon" style="color:var(--miwa-400)"/>
          <div>
            <h3 class="settings-card-title">Moteur d'Intelligence Artificielle</h3>
            <p class="settings-card-sub">Personnalisez le comportement de l'IA</p>
          </div>
        </div>
        <div class="form-grid">
          <div class="form-group full-width">
            <label>Modèle IA</label>
            <select v-model="settings.aiModel" class="form-input">
              <option value="miwa-custom">MiWa-Custom (Optimisé)</option>
              <option value="gpt-4">GPT-4</option>
              <option value="claude">Claude 3.5</option>
            </select>
          </div>
          <div class="form-group full-width">
            <div class="range-header">
              <label>Créativité</label>
              <div class="range-value">{{ settings.creativity }}%</div>
            </div>
            <input v-model="settings.creativity" type="range" min="0" max="100" class="range-input"/>
            <div class="range-hints"><span>Précis</span><span>Créatif</span></div>
          </div>
        </div>
        <div class="toggle-grid">
          <div class="toggle-item" v-for="opt in aiOptions" :key="opt.id">
            <div class="toggle-icon"><component :is="opt.icon" :size="16"/></div>
            <div class="toggle-text">
              <p class="toggle-label">{{ opt.label }}</p>
              <p class="toggle-sub">{{ opt.desc }}</p>
            </div>
            <label class="toggle-switch">
              <input type="checkbox" v-model="settings[opt.key]" class="sr-only"/>
              <div class="toggle-track" :class="{on: settings[opt.key]}">
                <div class="toggle-thumb"/>
              </div>
            </label>
          </div>
        </div>
      </div>
    </div>

    <!-- Notifications -->
    <div v-if="activeTab==='notifications'" class="settings-content">
      <div class="settings-card">
        <div class="settings-card-header">
          <Bell :size="18" class="settings-icon"/>
          <div>
            <h3 class="settings-card-title">Préférences de notifications</h3>
            <p class="settings-card-sub">Choisissez les alertes à recevoir</p>
          </div>
        </div>
        <div class="notif-list">
          <div class="toggle-item" v-for="n in notifications" :key="n.id">
            <div class="toggle-icon"><component :is="n.icon" :size="16"/></div>
            <div class="toggle-text">
              <p class="toggle-label">{{ n.label }}</p>
              <p class="toggle-sub">{{ n.desc }}</p>
            </div>
            <label class="toggle-switch">
              <input type="checkbox" v-model="n.enabled" class="sr-only"/>
              <div class="toggle-track" :class="{on: n.enabled}">
                <div class="toggle-thumb"/>
              </div>
            </label>
          </div>
        </div>
      </div>
    </div>

    <!-- Security -->
    <div v-if="activeTab==='security'" class="settings-content">
      <div class="settings-card">
        <div class="settings-card-header">
          <ShieldCheck :size="18" class="settings-icon" style="color:var(--success)"/>
          <div>
            <h3 class="settings-card-title">Sécurité du compte</h3>
            <p class="settings-card-sub">Gérez l'accès et la protection</p>
          </div>
        </div>
        <div class="security-list">
          <div class="security-item">
            <div class="security-left">
              <div class="security-icon"><KeyRound :size="18"/></div>
              <div>
                <p class="security-title">Authentification 2FA</p>
                <p class="security-sub">Protégez l'accès admin avec une deuxième vérification</p>
              </div>
            </div>
            <button class="btn-primary btn-sm">Activer</button>
          </div>
          <div class="security-item">
            <div class="security-left">
              <div class="security-icon"><Monitor :size="18"/></div>
              <div>
                <p class="security-title">Sessions actives</p>
                <p class="security-sub">3 appareils connectés actuellement</p>
              </div>
            </div>
            <button class="btn-secondary btn-sm">Gérer</button>
          </div>
          <div class="security-item">
            <div class="security-left">
              <div class="security-icon"><Lock :size="18"/></div>
              <div>
                <p class="security-title">Mot de passe</p>
                <p class="security-sub">Modifié il y a 3 mois — Niveau : Fort</p>
              </div>
            </div>
            <button class="btn-secondary btn-sm">Modifier</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { Save, Globe, Languages, Sparkles, Bell, ShieldCheck, KeyRound, Monitor, Lock, Zap, Leaf, CreditCard, Mail, AlertTriangle } from 'lucide-vue-next';
import { api } from '../../services/api';

const activeTab = ref('general');
const saving = ref(false);

const tabs = [
  { id:'general', label:'Général', icon:Globe },
  { id:'ai', label:'Intelligence IA', icon:Sparkles },
  { id:'notifications', label:'Notifications', icon:Bell },
  { id:'security', label:'Sécurité', icon:ShieldCheck },
];

const settings = ref({
  siteName:'MiWa - Voyage au Bénin', contactEmail:'contact@miwa.travel',
  description:'Plateforme de voyage intelligente pour découvrir le Bénin',
  language:'fr', timezone:'Africa/Porto-Novo', currency:'EUR', dateFormat:'DD/MM/YYYY',
  aiModel:'miwa-custom', creativity:75, autoOptimize:true, ecoMode:false,
});

const aiOptions = [
  { id:'opt', label:'Optimisation auto', desc:'Améliorer avec les retours utilisateurs', key:'autoOptimize', icon:Zap },
  { id:'eco', label:'Mode éco', desc:'Privilégier les options durables', key:'ecoMode', icon:Leaf },
];

const notifications = ref([
  { id:1, label:'Nouvelles réservations', desc:'Alerte pour chaque réservation confirmée', enabled:true, icon:CreditCard },
  { id:2, label:'Nouveaux avis', desc:'Notifié à chaque commentaire client', enabled:true, icon:Bell },
  { id:3, label:'Rapports hebdomadaires', desc:'Résumé envoyé par email chaque lundi', enabled:false, icon:Mail },
  { id:4, label:'Alertes système', desc:'Incidents et maintenance planifiée', enabled:true, icon:AlertTriangle },
]);

const save = async () => {
  saving.value = true;
  try {
    await api.post('/admin/settings', { ...settings.value, notifications: notifications.value });
  } catch (e) { console.error(e); }
  finally { saving.value = false; }
};
</script>

<style scoped>
.page{display:flex;flex-direction:column;gap:24px;padding-bottom:48px;}
.page-header{display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px;}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;color:var(--miwa-400);margin-bottom:8px;}
.dot{width:6px;height:6px;border-radius:50%;background:var(--miwa-500);box-shadow:0 0 6px var(--miwa-500);animation:pulse-dot 2s infinite;}
.page-title{font-size:28px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em;}
.page-sub{font-size:13px;color:var(--neutral-500);margin-top:4px;}
.header-actions{display:flex;gap:10px;align-items:center;}
.btn-primary{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:var(--radius-md);background:linear-gradient(135deg,var(--miwa-500),var(--miwa-600));color:#fff;font-size:13px;font-weight:500;border:none;cursor:pointer;transition:all var(--transition-default);}
.btn-primary:hover:not(:disabled){box-shadow:0 4px 16px rgba(45,156,219,.3);transform:translateY(-1px);}
.btn-primary:disabled{opacity:.6;cursor:not-allowed;}
.btn-secondary{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:var(--radius-md);background:var(--surface-raised);border:1px solid var(--border-default);color:var(--neutral-300);font-size:13px;font-weight:500;cursor:pointer;transition:all var(--transition-default);}
.btn-secondary:hover{border-color:var(--border-hover);color:var(--neutral-100);}
.btn-sm{height:32px;padding:0 14px;font-size:12px;}

/* Tabs */
.tabs-bar{display:flex;gap:0;border-bottom:1px solid var(--border-default);}
.tab-btn{display:inline-flex;align-items:center;gap:7px;padding:10px 18px;font-size:13px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:color var(--transition-default);position:relative;}
.tab-btn:hover{color:var(--neutral-200);}
.tab-btn.active{color:var(--miwa-400);}
.tab-indicator{position:absolute;bottom:-1px;left:0;right:0;height:2px;background:var(--miwa-500);border-radius:var(--radius-full) var(--radius-full) 0 0;}

/* Settings card */
.settings-content{display:flex;flex-direction:column;gap:16px;}
.settings-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden;}
.settings-card-header{display:flex;align-items:center;gap:14px;padding:20px 24px;border-bottom:1px solid var(--border-default);}
.settings-icon{color:var(--miwa-400);}
.settings-card-title{font-size:14px;font-weight:600;color:var(--neutral-200);}
.settings-card-sub{font-size:12px;color:var(--neutral-500);margin-top:2px;}
.form-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;padding:20px 24px;}
@media(max-width:700px){.form-grid{grid-template-columns:1fr;}}
.form-group{display:flex;flex-direction:column;gap:6px;}
.full-width{grid-column:1/-1;}
.form-group label{font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.05em;color:var(--neutral-500);}
.form-input{height:40px;background:var(--surface-base);border:1px solid var(--border-default);border-radius:var(--radius-md);padding:0 14px;font-size:13px;color:var(--neutral-200);outline:none;transition:border-color var(--transition-default);width:100%;}
.form-input:focus{border-color:var(--border-focus);}
.form-textarea{height:auto;padding:12px 14px;resize:vertical;}
select.form-input{cursor:pointer;}

/* Range */
.range-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;}
.range-value{font-size:13px;font-weight:600;color:var(--miwa-400);background:rgba(45,156,219,.1);padding:2px 10px;border-radius:var(--radius-full);}
.range-input{width:100%;height:6px;appearance:none;background:rgba(255,255,255,.06);border-radius:var(--radius-full);outline:none;cursor:pointer;accent-color:var(--miwa-500);}
.range-hints{display:flex;justify-content:space-between;margin-top:6px;font-size:11px;color:var(--neutral-600);}

/* Toggles */
.toggle-grid{display:flex;flex-direction:column;gap:1px;padding:0 24px 20px;}
.notif-list{display:flex;flex-direction:column;gap:1px;}
.toggle-item{display:flex;align-items:center;gap:14px;padding:14px;border-radius:var(--radius-lg);background:rgba(255,255,255,.02);transition:background var(--transition-fast);margin-bottom:4px;}
.toggle-item:hover{background:rgba(255,255,255,.04);}
.notif-list .toggle-item{border-radius:0;margin:0;padding:16px 24px;background:none;border-bottom:1px solid rgba(255,255,255,.04);}
.notif-list .toggle-item:last-child{border-bottom:none;}
.toggle-icon{width:36px;height:36px;border-radius:var(--radius-md);background:rgba(45,156,219,.1);color:var(--miwa-400);display:flex;align-items:center;justify-content:center;flex-shrink:0;}
.toggle-text{flex:1;}
.toggle-label{font-size:13px;font-weight:500;color:var(--neutral-200);}
.toggle-sub{font-size:12px;color:var(--neutral-600);margin-top:2px;}
.toggle-switch{flex-shrink:0;cursor:pointer;}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);}
.toggle-track{width:44px;height:24px;border-radius:var(--radius-full);background:rgba(255,255,255,.08);border:1px solid var(--border-default);position:relative;transition:all var(--transition-default);}
.toggle-track.on{background:rgba(45,156,219,.3);border-color:rgba(45,156,219,.4);}
.toggle-thumb{width:18px;height:18px;border-radius:50%;background:var(--neutral-500);position:absolute;top:2px;left:2px;transition:all var(--transition-default);box-shadow:0 1px 3px rgba(0,0,0,.4);}
.toggle-track.on .toggle-thumb{left:22px;background:var(--miwa-400);}

/* Security */
.security-list{display:flex;flex-direction:column;}
.security-item{display:flex;align-items:center;justify-content:space-between;padding:18px 24px;border-bottom:1px solid rgba(255,255,255,.04);gap:16px;}
.security-item:last-child{border-bottom:none;}
.security-left{display:flex;align-items:center;gap:14px;}
.security-icon{width:40px;height:40px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;flex-shrink:0;}
.security-title{font-size:13px;font-weight:500;color:var(--neutral-200);}
.security-sub{font-size:12px;color:var(--neutral-600);margin-top:2px;}
@keyframes pulse-dot{0%,100%{opacity:1}50%{opacity:.4}}
</style>
