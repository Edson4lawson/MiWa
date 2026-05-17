<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Itinéraires IA</div>
        <h1 class="page-title">Itinéraires IA</h1>
        <p class="page-sub">Circuits générés par intelligence artificielle</p>
      </div>
      <div class="header-actions">
        <button class="btn-secondary"><Download :size="15"/>Exporter CSV</button>
        <button class="btn-primary"><Plus :size="15"/>Nouvel itinéraire</button>
      </div>
    </div>

    <!-- Stats -->
    <div class="stats-grid">
      <div class="stat-card" v-for="s in summaryStats" :key="s.label" :style="{'--c':s.color,'--crgb':s.rgb}">
        <div class="stat-icon"><component :is="s.icon" :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">{{ s.label }}</p>
          <p class="stat-value">{{ s.value }}</p>
        </div>
        <span class="stat-badge">{{ s.sub }}</span>
      </div>
    </div>

    <!-- Filters -->
    <div class="filters-bar">
      <div class="search-wrap">
        <Search :size="15" class="search-icon"/>
        <input v-model="searchQuery" type="text" placeholder="Rechercher un client, destination..." class="search-input"/>
      </div>
      <div class="filter-tabs">
        <button v-for="f in filterOptions" :key="f.value" @click="filterStatus=f.value"
          class="filter-tab" :class="{active:filterStatus===f.value}">{{ f.label }}</button>
      </div>
    </div>

    <!-- Table -->
    <div class="table-card">
      <table v-if="filtered.length" class="data-table">
        <thead>
          <tr>
            <th>Client</th>
            <th>Destination</th>
            <th>Durée</th>
            <th>Score IA</th>
            <th>Statut</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in filtered" :key="item.id" class="table-row">
            <td>
              <div class="user-cell">
                <div class="avatar" :style="{background:avatarColor(item.client)}">{{ item.client.split(' ').map(w=>w[0]).join('').toUpperCase() }}</div>
                <span class="user-name">{{ item.client }}</span>
              </div>
            </td>
            <td>
              <div class="dest-cell">
                <MapPin :size="13" class="dest-icon"/>{{ item.destination }}
              </div>
            </td>
            <td>
              <div class="duration-cell">
                <Clock :size="13"/>{{ item.duration }} jours
              </div>
            </td>
            <td>
              <div class="score-cell">
                <div class="score-bar-track">
                  <div class="score-bar" :style="{width:'96%'}"/>
                </div>
                <span class="score-val">4.8</span>
              </div>
            </td>
            <td>
              <span class="badge" :class="item.status==='completed'?'badge-success':'badge-info'">
                <span class="bdot"/>{{ item.status==='completed'?'Complété':'En cours' }}
              </span>
            </td>
            <td>
              <div class="row-actions">
                <button class="icon-btn" @click="viewingItinerary=item" title="Aperçu"><Eye :size="13"/></button>
                <button class="icon-btn" title="Modifier"><Pencil :size="13"/></button>
                <button class="icon-btn danger" title="Supprimer"><Trash2 :size="13"/></button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-else class="empty-state">
        <Sparkles :size="36" class="empty-icon"/>
        <p class="empty-title">Aucun itinéraire</p>
        <p class="empty-sub">Générez votre premier itinéraire IA</p>
        <button class="btn-primary mt-4"><Plus :size="14"/>Créer un itinéraire</button>
      </div>
    </div>

    <!-- Preview Modal -->
    <Teleport to="body">
      <div v-if="viewingItinerary" class="modal-overlay" @click.self="viewingItinerary=null">
        <div class="modal">
          <div class="modal-header">
            <div class="modal-title-wrap">
              <div class="modal-avatar" :style="{background:avatarColor(viewingItinerary.client)}">
                {{ viewingItinerary.client.split(' ').map(w=>w[0]).join('').toUpperCase() }}
              </div>
              <div>
                <h3 class="modal-title">{{ viewingItinerary.client }}</h3>
                <p class="modal-sub">{{ viewingItinerary.destination }}</p>
              </div>
            </div>
            <button class="modal-close" @click="viewingItinerary=null"><X :size="15"/></button>
          </div>
          <div class="modal-body">
            <div class="modal-stats">
              <div class="modal-stat">
                <p class="ms-label">Durée</p>
                <p class="ms-val">{{ viewingItinerary.duration }} jours</p>
              </div>
              <div class="modal-stat">
                <p class="ms-label">Score IA</p>
                <p class="ms-val text-success">4.8/5</p>
              </div>
              <div class="modal-stat">
                <p class="ms-label">Statut</p>
                <span class="badge" :class="viewingItinerary.status==='completed'?'badge-success':'badge-info'">
                  <span class="bdot"/>{{ viewingItinerary.status==='completed'?'Complété':'En cours' }}
                </span>
              </div>
            </div>
            <div class="ai-insight">
              <div class="ai-badge"><Sparkles :size="12"/>Insight IA</div>
              <p>Itinéraire optimisé pour une expérience culturelle immersive au Bénin. Taux de complétion prévu: <strong class="text-miwa">94%</strong>.</p>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn-secondary" @click="viewingItinerary=null">Fermer</button>
            <button class="btn-primary"><Download :size="14"/>Exporter PDF</button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { Plus, Search, Eye, Trash2, Download, MapPin, Clock, Sparkles, Pencil, X, Zap, CheckSquare, BarChart2, Star } from 'lucide-vue-next';
import { api } from '../../services/api';

const searchQuery = ref('');
const filterStatus = ref('');
const itineraries = ref([]);
const viewingItinerary = ref(null);

const filterOptions = [
  { label:'Tous', value:'' },
  { label:'En cours', value:'active' },
  { label:'Complétés', value:'completed' },
];

const summaryStats = [
  { label:'Total générés', value:'1,429', sub:'+128 ce mois', icon:Zap, color:'#2D9CDB', rgb:'45,156,219' },
  { label:'En cours', value:'342', sub:'24%', icon:BarChart2, color:'#F59E0B', rgb:'245,158,11' },
  { label:'Complétés', value:'987', sub:'69%', icon:CheckSquare, color:'#10B981', rgb:'16,185,129' },
  { label:'Satisfaction', value:'4.8/5', sub:'+0.2', icon:Star, color:'#8B5CF6', rgb:'139,92,246' },
];

const colors = ['#2D9CDB','#10B981','#8B5CF6','#F59E0B','#EF4444','#06B6D4','#EC4899'];
const avatarColor = n => colors[n.charCodeAt(0) % colors.length];

const filtered = computed(() => itineraries.value.filter(i => {
  const s = searchQuery.value.toLowerCase();
  return (!s || i.client.toLowerCase().includes(s) || i.destination.toLowerCase().includes(s))
    && (!filterStatus.value || i.status === filterStatus.value);
}));

onMounted(async () => {
  try {
    const data = await api.get('/admin/itineraries');
    const items = data?.data || data || [];
    if (items && Array.isArray(items)) {
      itineraries.value = items.map(t => ({
        id: t.id, client: t.title || 'Voyage',
        destination: t.location || 'Bénin',
        duration: t.duration || 3, status: 'active'
      }));
    }
  } catch { /* fallback */ }
  if (!itineraries.value.length) {
    itineraries.value = [
      { id:1, client:'Marie Dupont', destination:'Cotonou', duration:7, status:'active' },
      { id:2, client:'Jean Martin', destination:'Ouidah', duration:5, status:'completed' },
      { id:3, client:'Sophie Leroy', destination:'Porto-Novo', duration:4, status:'active' },
      { id:4, client:'Pierre Durand', destination:'Grand-Popo', duration:3, status:'completed' },
      { id:5, client:'Claire Bernard', destination:'Abomey', duration:6, status:'active' },
    ];
  }
});
</script>

<style scoped>
.page{display:flex;flex-direction:column;gap:24px;padding-bottom:48px;}
.page-header{display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px;}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;color:var(--miwa-400);margin-bottom:8px;}
.dot{width:6px;height:6px;border-radius:50%;background:var(--miwa-500);box-shadow:0 0 6px var(--miwa-500);animation:pulse-dot 2s infinite;}
.page-title{font-size:28px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em;}
.page-sub{font-size:13px;color:var(--neutral-500);margin-top:4px;}
.header-actions{display:flex;gap:10px;}
.btn-primary{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:var(--radius-md);background:linear-gradient(135deg,var(--miwa-500),var(--miwa-600));color:#fff;font-size:13px;font-weight:500;border:none;cursor:pointer;transition:all var(--transition-default);}
.btn-primary:hover{box-shadow:0 4px 16px rgba(45,156,219,.3);transform:translateY(-1px);}
.mt-4{margin-top:16px;}
.btn-secondary{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:var(--radius-md);background:var(--surface-raised);border:1px solid var(--border-default);color:var(--neutral-300);font-size:13px;font-weight:500;cursor:pointer;transition:all var(--transition-default);}
.btn-secondary:hover{border-color:var(--border-hover);color:var(--neutral-100);}
.stats-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;}
@media(max-width:900px){.stats-grid{grid-template-columns:repeat(2,1fr);}}
.stat-card{display:flex;align-items:center;gap:14px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);padding:18px 20px;transition:all var(--transition-slow);}
.stat-card:hover{border-color:rgba(var(--crgb),.3);box-shadow:0 0 20px rgba(var(--crgb),.08);transform:translateY(-1px);}
.stat-icon{width:40px;height:40px;border-radius:var(--radius-md);background:rgba(var(--crgb),.1);border:1px solid rgba(var(--crgb),.15);display:flex;align-items:center;justify-content:center;color:var(--c);flex-shrink:0;}
.stat-info{flex:1;}
.stat-label{font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);margin-bottom:4px;}
.stat-value{font-size:22px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em;}
.stat-badge{font-size:11px;font-weight:600;color:var(--c);background:rgba(var(--crgb),.1);padding:2px 8px;border-radius:var(--radius-full);}
.filters-bar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;}
.search-wrap{position:relative;flex:1;min-width:220px;max-width:380px;}
.search-icon{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--neutral-500);}
.search-input{width:100%;height:40px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:0 16px 0 42px;font-size:13px;color:var(--neutral-200);outline:none;transition:border-color var(--transition-default);}
.search-input:focus{border-color:var(--border-focus);}
.search-input::placeholder{color:var(--neutral-600);}
.filter-tabs{display:flex;gap:4px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:4px;}
.filter-tab{padding:6px 16px;border-radius:var(--radius-md);font-size:12px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:all var(--transition-default);}
.filter-tab:hover{color:var(--neutral-200);}
.filter-tab.active{background:rgba(45,156,219,.12);color:var(--miwa-400);}
.table-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden;}
.data-table{width:100%;border-collapse:collapse;}
.data-table th{padding:12px 20px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);text-align:left;border-bottom:1px solid var(--border-default);}
.table-row{transition:background var(--transition-fast);}
.table-row:hover{background:rgba(255,255,255,.025);}
.data-table td{padding:14px 20px;font-size:13px;color:var(--neutral-300);border-bottom:1px solid rgba(255,255,255,.04);}
.user-cell{display:flex;align-items:center;gap:10px;}
.avatar{width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;color:#fff;flex-shrink:0;}
.user-name{font-size:13px;font-weight:500;color:var(--neutral-200);}
.dest-cell,.duration-cell{display:inline-flex;align-items:center;gap:6px;color:var(--neutral-400);}
.dest-icon{color:var(--miwa-500);}
.score-cell{display:flex;align-items:center;gap:8px;}
.score-bar-track{width:60px;height:5px;background:rgba(255,255,255,.05);border-radius:var(--radius-full);overflow:hidden;}
.score-bar{height:100%;background:linear-gradient(90deg,var(--miwa-600),var(--miwa-400));border-radius:var(--radius-full);}
.score-val{font-size:12px;font-weight:600;color:var(--miwa-400);}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 10px;border-radius:var(--radius-full);font-size:12px;font-weight:500;}
.bdot{width:5px;height:5px;border-radius:50%;flex-shrink:0;}
.badge-success{background:var(--success-light);color:var(--success);}.badge-success .bdot{background:var(--success);}
.badge-info{background:var(--info-light);color:var(--info);}.badge-info .bdot{background:var(--info);}
.row-actions{display:flex;gap:4px;opacity:0;transition:opacity var(--transition-default);}
.table-row:hover .row-actions{opacity:1;}
.icon-btn{width:28px;height:28px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default);}
.icon-btn:hover{background:rgba(255,255,255,.08);color:var(--neutral-200);}
.icon-btn.danger:hover{background:var(--error-light);border-color:var(--error-border);color:var(--error);}
.empty-state{padding:64px 24px;display:flex;flex-direction:column;align-items:center;gap:10px;}
.empty-icon{color:var(--miwa-500);opacity:.4;}
.empty-title{font-size:16px;font-weight:600;color:var(--neutral-300);}
.empty-sub{font-size:13px;color:var(--neutral-600);}
/* Modal */
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.65);backdrop-filter:blur(4px);z-index:100;display:flex;align-items:center;justify-content:center;padding:20px;}
.modal{background:var(--surface-overlay);border:1px solid var(--border-default);border-radius:var(--radius-xl);width:100%;max-width:480px;box-shadow:var(--shadow-xl);}
.modal-header{display:flex;align-items:center;justify-content:space-between;padding:20px 24px;border-bottom:1px solid var(--border-default);}
.modal-title-wrap{display:flex;align-items:center;gap:12px;}
.modal-avatar{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;color:#fff;flex-shrink:0;}
.modal-title{font-size:16px;font-weight:600;color:var(--neutral-200);}
.modal-sub{font-size:12px;color:var(--miwa-400);margin-top:2px;}
.modal-close{width:32px;height:32px;border-radius:var(--radius-md);background:none;border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default);}
.modal-close:hover{background:var(--error-light);border-color:var(--error-border);color:var(--error);}
.modal-body{padding:24px;display:flex;flex-direction:column;gap:20px;}
.modal-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}
.modal-stat{padding:14px;border-radius:var(--radius-lg);background:rgba(255,255,255,.03);border:1px solid var(--border-default);text-align:center;}
.ms-label{font-size:10px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);margin-bottom:6px;}
.ms-val{font-size:18px;font-weight:700;color:var(--neutral-200);}
.text-success{color:var(--success)!important;}
.text-miwa{color:var(--miwa-400);}
.ai-insight{background:linear-gradient(135deg,rgba(45,156,219,.06),rgba(16,185,129,.04));border:1px solid rgba(45,156,219,.15);border-radius:var(--radius-lg);padding:16px;}
.ai-badge{display:inline-flex;align-items:center;gap:6px;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--miwa-400);background:rgba(45,156,219,.1);padding:3px 10px;border-radius:var(--radius-full);margin-bottom:10px;}
.ai-insight p{font-size:13px;color:var(--neutral-400);line-height:1.6;}
.ai-insight strong{color:var(--neutral-200);}
.modal-footer{display:flex;justify-content:flex-end;gap:10px;padding:16px 24px;border-top:1px solid var(--border-default);}
@keyframes pulse-dot{0%,100%{opacity:1}50%{opacity:.4}}
</style>
