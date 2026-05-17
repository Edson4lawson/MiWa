<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Réservations</div>
        <h1 class="page-title">Réservations</h1>
        <p class="page-sub">Suivi en temps réel des voyages réservés</p>
      </div>
      <div class="header-actions">
        <button class="btn-secondary"><Download :size="15"/>Exporter CSV</button>
        <button class="btn-primary"><Plus :size="15"/>Nouvelle réservation</button>
      </div>
    </div>

    <!-- Stats Row -->
    <div class="stats-grid">
      <div class="stat-card" v-for="s in stats" :key="s.label" :style="{'--c':s.color,'--crgb':s.rgb}">
        <div class="stat-icon"><component :is="s.icon" :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">{{ s.label }}</p>
          <p class="stat-value">{{ s.value }}</p>
        </div>
        <span class="stat-badge">{{ s.trend }}</span>
      </div>
    </div>

    <!-- Filters -->
    <div class="filters-bar">
      <div class="search-wrap">
        <Search :size="15" class="search-icon"/>
        <input v-model="search" type="text" placeholder="Rechercher un client, destination..." class="search-input"/>
      </div>
      <div class="filter-tabs">
        <button v-for="f in filters" :key="f.value" @click="activeFilter=f.value"
          class="filter-tab" :class="{active: activeFilter===f.value}">
          {{ f.label }}
          <span class="filter-count" v-if="f.count">{{ f.count }}</span>
        </button>
      </div>
    </div>

    <!-- Table -->
    <div class="table-card">
      <table class="data-table">
        <thead>
          <tr>
            <th>Client</th>
            <th>Destination</th>
            <th>Dates</th>
            <th>Montant</th>
            <th>Statut</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in filtered" :key="r.id" class="table-row">
            <td>
              <div class="user-cell">
                <div class="avatar" :style="{background: avatarColor(r.client)}">{{ r.client[0] }}</div>
                <div>
                  <p class="user-name">{{ r.client }}</p>
                  <p class="user-email">{{ r.email }}</p>
                </div>
              </div>
            </td>
            <td>
              <div class="dest-cell">
                <MapPin :size="13" class="dest-icon"/>
                {{ r.destination }}
              </div>
            </td>
            <td class="muted">
              <div class="date-cell">
                <Calendar :size="13"/>
                {{ r.dates }}
              </div>
            </td>
            <td class="amount">{{ r.amount }}</td>
            <td>
              <span class="badge" :class="statusClass(r.status)">
                <span class="bdot"/>{{ r.status }}
              </span>
            </td>
            <td>
              <div class="row-actions">
                <button class="icon-btn" title="Voir"><Eye :size="14"/></button>
                <button class="icon-btn danger" title="Annuler"><X :size="14"/></button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="!filtered.length" class="empty-state">
        <CalendarX :size="36" class="empty-icon"/>
        <p>Aucune réservation trouvée</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { Download, Plus, Search, MapPin, Calendar, Eye, X, CalendarX, CreditCard, CheckCircle, Clock, XCircle } from 'lucide-vue-next';

const search = ref('');
const activeFilter = ref('all');

const stats = [
  { label:'Total', value:'4', trend:'+12%', icon:CreditCard, color:'#2D9CDB', rgb:'45,156,219' },
  { label:'Confirmées', value:'2', trend:'50%', icon:CheckCircle, color:'#10B981', rgb:'16,185,129' },
  { label:'En attente', value:'1', trend:'25%', icon:Clock, color:'#F59E0B', rgb:'245,158,11' },
  { label:'Annulées', value:'1', trend:'25%', icon:XCircle, color:'#EF4444', rgb:'239,68,68' },
];

const filters = [
  { label:'Toutes', value:'all', count:4 },
  { label:'Confirmées', value:'Confirmé', count:2 },
  { label:'En attente', value:'En attente', count:1 },
  { label:'Annulées', value:'Annulé', count:1 },
];

const reservations = ref([
  { id:1, client:'Marie Dupont', email:'marie@email.com', destination:'Cotonou', dates:'15-22 Mai', amount:'€1,450', status:'Confirmé' },
  { id:2, client:'Jean Martin', email:'jean@email.com', destination:'Ouidah', dates:'20-25 Mai', amount:'€890', status:'En attente' },
  { id:3, client:'Sophie Leroy', email:'sophie@email.com', destination:'Porto-Novo', dates:'1-5 Juin', amount:'€650', status:'Confirmé' },
  { id:4, client:'Pierre Durand', email:'pierre@email.com', destination:'Grand-Popo', dates:'10-13 Juin', amount:'€520', status:'Annulé' },
]);

const filtered = computed(() => reservations.value.filter(r => {
  const q = search.value.toLowerCase();
  const matchSearch = !q || r.client.toLowerCase().includes(q) || r.destination.toLowerCase().includes(q);
  const matchFilter = activeFilter.value === 'all' || r.status === activeFilter.value;
  return matchSearch && matchFilter;
}));

const statusClass = s => ({ 'badge-success':s==='Confirmé', 'badge-warning':s==='En attente', 'badge-error':s==='Annulé' });
const colors = ['#2D9CDB','#10B981','#8B5CF6','#F59E0B','#EF4444','#06B6D4'];
const avatarColor = name => colors[name.charCodeAt(0) % colors.length];
</script>

<style scoped>
.page { display:flex;flex-direction:column;gap:24px;padding-bottom:48px; }
.page-header { display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px; }
.eyebrow { display:inline-flex;align-items:center;gap:8px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;color:var(--miwa-400);margin-bottom:8px; }
.dot { width:6px;height:6px;border-radius:50%;background:var(--miwa-500);box-shadow:0 0 6px var(--miwa-500);animation:pulse-dot 2s infinite; }
.page-title { font-size:28px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em; }
.page-sub { font-size:13px;color:var(--neutral-500);margin-top:4px; }
.header-actions { display:flex;gap:10px;align-items:center; }
.btn-primary { display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:var(--radius-md);background:linear-gradient(135deg,var(--miwa-500),var(--miwa-600));color:#fff;font-size:13px;font-weight:500;border:none;cursor:pointer;transition:all var(--transition-default); }
.btn-primary:hover { box-shadow:0 4px 16px rgba(45,156,219,0.3);transform:translateY(-1px); }
.btn-secondary { display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:var(--radius-md);background:var(--surface-raised);border:1px solid var(--border-default);color:var(--neutral-300);font-size:13px;font-weight:500;cursor:pointer;transition:all var(--transition-default); }
.btn-secondary:hover { border-color:var(--border-hover);color:var(--neutral-100); }

/* Stats */
.stats-grid { display:grid;grid-template-columns:repeat(4,1fr);gap:12px; }
@media(max-width:900px){.stats-grid{grid-template-columns:repeat(2,1fr);}}
.stat-card { display:flex;align-items:center;gap:14px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);padding:18px 20px;transition:all var(--transition-slow); }
.stat-card:hover { border-color:rgba(var(--crgb),.3);box-shadow:0 0 20px rgba(var(--crgb),.08);transform:translateY(-1px); }
.stat-icon { width:40px;height:40px;border-radius:var(--radius-md);background:rgba(var(--crgb),.1);border:1px solid rgba(var(--crgb),.15);display:flex;align-items:center;justify-content:center;color:var(--c);flex-shrink:0; }
.stat-info { flex:1;min-width:0; }
.stat-label { font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);margin-bottom:4px; }
.stat-value { font-size:22px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em; }
.stat-badge { font-size:11px;font-weight:600;color:var(--c);background:rgba(var(--crgb),.1);padding:2px 8px;border-radius:var(--radius-full); }

/* Filters */
.filters-bar { display:flex;align-items:center;gap:12px;flex-wrap:wrap; }
.search-wrap { position:relative;flex:1;min-width:220px;max-width:380px; }
.search-icon { position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--neutral-500); }
.search-input { width:100%;height:40px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:0 16px 0 42px;font-size:13px;color:var(--neutral-200);outline:none;transition:border-color var(--transition-default); }
.search-input:focus { border-color:var(--border-focus); }
.search-input::placeholder { color:var(--neutral-600); }
.filter-tabs { display:flex;gap:4px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:4px; }
.filter-tab { display:inline-flex;align-items:center;gap:6px;padding:6px 14px;border-radius:var(--radius-md);font-size:12px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:all var(--transition-default); }
.filter-tab:hover { color:var(--neutral-200); }
.filter-tab.active { background:rgba(45,156,219,.12);color:var(--miwa-400); }
.filter-count { font-size:10px;background:rgba(255,255,255,.08);padding:1px 6px;border-radius:var(--radius-full);color:var(--neutral-400); }

/* Table */
.table-card { background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden; }
.data-table { width:100%;border-collapse:collapse; }
.data-table th { padding:12px 20px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);text-align:left;border-bottom:1px solid var(--border-default);background:rgba(255,255,255,.01); }
.table-row { transition:background var(--transition-fast); }
.table-row:hover { background:rgba(255,255,255,.025); }
.data-table td { padding:16px 20px;font-size:13px;color:var(--neutral-300);border-bottom:1px solid rgba(255,255,255,.04); }
.user-cell { display:flex;align-items:center;gap:12px; }
.avatar { width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;color:#fff;flex-shrink:0; }
.user-name { font-size:13px;font-weight:500;color:var(--neutral-200);margin-bottom:2px; }
.user-email { font-size:11px;color:var(--neutral-600); }
.dest-cell { display:inline-flex;align-items:center;gap:6px;color:var(--neutral-300); }
.dest-icon { color:var(--miwa-500); }
.date-cell { display:inline-flex;align-items:center;gap:6px;color:var(--neutral-500); }
.muted { color:var(--neutral-500)!important; }
.amount { font-weight:600;color:var(--neutral-200)!important; }
.badge { display:inline-flex;align-items:center;gap:5px;padding:3px 10px;border-radius:var(--radius-full);font-size:12px;font-weight:500; }
.bdot { width:5px;height:5px;border-radius:50%;flex-shrink:0; }
.badge-success { background:var(--success-light);color:var(--success); }.badge-success .bdot{background:var(--success);}
.badge-warning { background:var(--warning-light);color:var(--warning); }.badge-warning .bdot{background:var(--warning);}
.badge-error { background:var(--error-light);color:var(--error); }.badge-error .bdot{background:var(--error);}
.row-actions { display:flex;gap:4px;opacity:0;transition:opacity var(--transition-default); }
.table-row:hover .row-actions { opacity:1; }
.icon-btn { width:30px;height:30px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default); }
.icon-btn:hover { background:rgba(255,255,255,.08);color:var(--neutral-200); }
.icon-btn.danger:hover { background:var(--error-light);border-color:var(--error-border);color:var(--error); }
.empty-state { padding:60px 24px;display:flex;flex-direction:column;align-items:center;gap:12px;color:var(--neutral-500);font-size:14px; }
.empty-icon { opacity:.3; }
@keyframes pulse-dot { 0%,100%{opacity:1}50%{opacity:.4} }
</style>
