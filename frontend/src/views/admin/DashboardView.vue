<template>
  <div class="dash-page">
    <!-- Header -->
    <div class="dash-header">
      <div>
        <div class="dash-eyebrow">
          <span class="dash-dot" />
          Tableau de bord
        </div>
        <h1 class="dash-title">Vue d'ensemble</h1>
        <p class="dash-sub">Performance système · Mis à jour {{ lastUpdate }}</p>
      </div>
      <div class="dash-actions">
        <button class="btn-icon" @click="refreshData" :class="{ spin: refreshing }">
          <RefreshCw :size="16" />
        </button>
        <button class="btn-primary" @click="exportReport">
          <Download :size="15" />
          Rapport
        </button>
      </div>
    </div>

    <!-- KPI Grid -->
    <div class="kpi-grid">
      <AdminKpiCard
        v-for="kpi in kpis" :key="kpi.id"
        :title="kpi.title" :value="kpi.value"
        :change="kpi.change" :trend="kpi.trend"
        :icon="kpi.icon"
        :accent-color="kpi.accent"
        :accent-rgb="kpi.accentRgb"
        :loading="loading"
      />
    </div>

    <!-- Charts Row -->
    <div class="charts-row">
      <!-- Main Line Chart -->
      <div class="chart-card chart-main">
        <div class="chart-card-header">
          <div>
            <h3 class="card-title">Réservations mensuelles</h3>
            <p class="card-sub">Volume sur 12 mois</p>
          </div>
          <div class="period-tabs">
            <button
              v-for="p in ['7j','30j','12m']" :key="p"
              @click="selectedPeriod = p"
              class="period-btn"
              :class="{ active: selectedPeriod === p }"
            >{{ p }}</button>
          </div>
        </div>
        <div class="chart-wrap">
          <canvas ref="chartCanvas" />
        </div>
        <div class="chart-legend">
          <span class="legend-dot" style="background:var(--miwa-500)" />
          <span class="legend-label">Réservations</span>
          <span class="legend-value">+18% ce mois</span>
        </div>
      </div>

      <!-- NPS Widget -->
      <div class="chart-card nps-card">
        <h3 class="card-title">Satisfaction</h3>
        <p class="card-sub mb-6">Score NPS moyen</p>
        <div class="nps-ring-wrap">
          <svg viewBox="0 0 120 120" class="nps-svg">
            <circle cx="60" cy="60" r="50" fill="none" stroke="rgba(255,255,255,0.04)" stroke-width="8"/>
            <circle cx="60" cy="60" r="50" fill="none"
              stroke="var(--accent-500)" stroke-width="8"
              stroke-dasharray="314" :stroke-dashoffset="314*(1-satisfaction/100)"
              stroke-linecap="round"
              style="filter:drop-shadow(0 0 8px rgba(16,185,129,0.5));transform:rotate(-90deg);transform-origin:center;transition:stroke-dashoffset 1.2s cubic-bezier(.4,0,.2,1)"
            />
          </svg>
          <div class="nps-center">
            <span class="nps-score">{{ satisfaction }}</span>
            <span class="nps-label">EXCELLENT</span>
          </div>
        </div>
        <div class="nps-stats">
          <div class="nps-stat">
            <p class="nps-stat-label">Note</p>
            <p class="nps-stat-val">4.8<span>/5</span></p>
          </div>
          <div class="nps-divider"/>
          <div class="nps-stat">
            <p class="nps-stat-label">Avis</p>
            <p class="nps-stat-val">1,247</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Bottom Row -->
    <div class="bottom-row">
      <!-- Recent Trips Table -->
      <div class="chart-card table-card">
        <div class="table-header">
          <div>
            <h3 class="card-title">Itinéraires récents</h3>
            <p class="card-sub">Générés par l'IA</p>
          </div>
          <button class="btn-ghost" @click="$router.push('/admin/itineraries')">
            Voir tout <ChevronRight :size="14"/>
          </button>
        </div>

        <div v-if="loading" class="table-loading">
          <div v-for="n in 4" :key="n" class="skel-row">
            <div class="skel-avatar"/>
            <div class="skel-lines">
              <div class="skel-line w-32"/>
              <div class="skel-line w-20"/>
            </div>
          </div>
        </div>

        <table v-else class="data-table">
          <thead>
            <tr>
              <th>Utilisateur</th>
              <th>Destination</th>
              <th>Durée</th>
              <th>Statut</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in recentTrips" :key="item.id">
              <td>
                <div class="user-cell">
                  <div class="user-avatar">{{ item.user[0] }}</div>
                  <span>{{ item.user }}</span>
                </div>
              </td>
              <td>{{ item.dest }}</td>
              <td class="muted">{{ item.days }}j</td>
              <td>
                <span class="badge" :class="item.status === 'Validé' ? 'badge-success' : 'badge-info'">
                  <span class="badge-dot"/>{{ item.status }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="!loading && !recentTrips.length" class="empty-state">
          <MapPin :size="32" class="empty-icon"/>
          <p>Aucun itinéraire récent</p>
        </div>
      </div>

      <!-- Right column -->
      <div class="right-col">
        <!-- Quick Actions -->
        <div class="chart-card actions-card">
          <h3 class="card-title mb-4">Actions rapides</h3>
          <div class="actions-list">
            <button
              v-for="action in quickActions" :key="action.label"
              @click="action.fn"
              class="action-btn"
            >
              <div class="action-icon">
                <component :is="action.icon" :size="17"/>
              </div>
              <div class="action-text">
                <p class="action-label">{{ action.label }}</p>
                <p class="action-desc">{{ action.desc }}</p>
              </div>
              <ChevronRight :size="14" class="action-arrow"/>
            </button>
          </div>
        </div>

        <!-- AI Insight -->
        <div class="ai-card">
          <div class="ai-badge">
            <Sparkles :size="13"/>
            Insight IA
          </div>
          <p class="ai-text">
            Les itinéraires <strong>5 jours → Ouidah</strong> ont un taux de complétion
            <strong class="ai-highlight">34% supérieur</strong> à la moyenne.
          </p>
          <button class="ai-link">
            Explorer <ChevronRight :size="13"/>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue';
import { useRouter } from 'vue-router';
import { RefreshCw, Download, Users, Sparkles, CreditCard, CheckCircle, ChevronRight, Plus, FileText, Mail, MapPin } from 'lucide-vue-next';
import { api } from '../../services/api';
import AdminKpiCard from '../../components/admin/AdminKpiCard.vue';

const router = useRouter();
const loading = ref(true);
const refreshing = ref(false);
const selectedPeriod = ref('30j');
const lastUpdate = ref('--:--');
const satisfaction = ref(0);
const chartCanvas = ref(null);

const kpis = ref([
  { id:1, title:'Utilisateurs actifs', value:'—', change:'', trend:'up', icon:Users, accent:'#2D9CDB', accentRgb:'45,156,219' },
  { id:2, title:'Itinéraires générés', value:'—', change:'', trend:'up', icon:Sparkles, accent:'#10B981', accentRgb:'16,185,129' },
  { id:3, title:'Revenus mensuels', value:'—', change:'', trend:'up', icon:CreditCard, accent:'#F59E0B', accentRgb:'245,158,11' },
  { id:4, title:'Taux conversion', value:'—', change:'', trend:'up', icon:CheckCircle, accent:'#8B5CF6', accentRgb:'139,92,246' },
]);

const recentTrips = ref([]);

const quickActions = [
  { label:'Nouvel itinéraire', desc:'Générer via IA', icon:Plus, fn:()=>router.push('/admin/itineraries') },
  { label:'Rapport mensuel', desc:'Exporter en PDF', icon:FileText, fn:()=>{} },
  { label:'Message équipe', desc:'Notifier les admins', icon:Mail, fn:()=>{} },
];

const fetchDashboard = async () => {
  try {
    const data = await api.get('/admin/dashboard-stats');
    if (data?.kpis) data.kpis.forEach((k,i) => {
      if (kpis.value[i]) {
        kpis.value[i].value = String(k.value);
        kpis.value[i].change = (k.trendUp?'+':'')+k.trend+'%';
        kpis.value[i].trend = k.trendUp?'up':'down';
      }
    });
    if (data?.recentTrips) recentTrips.value = data.recentTrips;
    satisfaction.value = 86;
    lastUpdate.value = new Date().toLocaleTimeString('fr-FR',{hour:'2-digit',minute:'2-digit'});
  } catch {
    kpis.value[0].value='2,847'; kpis.value[0].change='+12%';
    kpis.value[1].value='1,429'; kpis.value[1].change='+24%';
    kpis.value[2].value='€84,230'; kpis.value[2].change='+8%';
    kpis.value[3].value='24.8%'; kpis.value[3].change='+2%';
    satisfaction.value = 86;
    recentTrips.value = [
      {id:1,user:'Marie Dupont',dest:'Cotonou',days:7,status:'Validé'},
      {id:2,user:'Jean Martin',dest:'Ouidah',days:5,status:'En attente'},
      {id:3,user:'Sophie Leroy',dest:'Porto-Novo',days:4,status:'Validé'},
      {id:4,user:'Pierre Durand',dest:'Grand-Popo',days:3,status:'En attente'},
    ];
    lastUpdate.value = new Date().toLocaleTimeString('fr-FR',{hour:'2-digit',minute:'2-digit'});
  } finally {
    loading.value = false;
  }
};

const refreshData = async () => {
  refreshing.value = true;
  await fetchDashboard();
  setTimeout(()=>{ refreshing.value=false; },600);
};
const exportReport = ()=>{};

const drawChart = () => {
  const canvas = chartCanvas.value;
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio||1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width*dpr;
  canvas.height = rect.height*dpr;
  ctx.scale(dpr,dpr);
  const data = [45,52,48,65,72,68,85,92,88,95,102,110];
  const max = Math.max(...data)*1.2;
  const w=rect.width, h=rect.height, pad=40;
  ctx.clearRect(0,0,w,h);
  // Grid
  ctx.strokeStyle='rgba(255,255,255,0.04)'; ctx.lineWidth=1;
  for(let i=0;i<=4;i++){const y=pad+(h-2*pad)*i/4;ctx.beginPath();ctx.moveTo(pad,y);ctx.lineTo(w-pad,y);ctx.stroke();}
  // Y labels
  ctx.fillStyle='#475569'; ctx.font='10px Inter,sans-serif'; ctx.textAlign='right';
  for(let i=0;i<=4;i++){const v=Math.round(max*(1-i/4));const y=pad+(h-2*pad)*i/4;ctx.fillText(v,pad-6,y+4);}
  // Gradient fill
  const grad=ctx.createLinearGradient(0,pad,0,h-pad);
  grad.addColorStop(0,'rgba(45,156,219,0.18)');
  grad.addColorStop(0.6,'rgba(45,156,219,0.06)');
  grad.addColorStop(1,'rgba(45,156,219,0)');
  ctx.beginPath();ctx.moveTo(pad,h-pad);
  data.forEach((v,i)=>{const x=pad+(w-2*pad)*i/(data.length-1);const y=h-pad-(v/max)*(h-2*pad);ctx.lineTo(x,y);});
  ctx.lineTo(w-pad,h-pad);ctx.closePath();ctx.fillStyle=grad;ctx.fill();
  // Line
  ctx.beginPath();ctx.strokeStyle='#2D9CDB';ctx.lineWidth=2.5;ctx.lineJoin='round';ctx.lineCap='round';
  data.forEach((v,i)=>{const x=pad+(w-2*pad)*i/(data.length-1);const y=h-pad-(v/max)*(h-2*pad);i===0?ctx.moveTo(x,y):ctx.lineTo(x,y);});
  ctx.stroke();
  // Dots
  data.forEach((v,i)=>{
    const x=pad+(w-2*pad)*i/(data.length-1);const y=h-pad-(v/max)*(h-2*pad);
    ctx.beginPath();ctx.fillStyle='#0A0F1A';ctx.arc(x,y,5,0,Math.PI*2);ctx.fill();
    ctx.beginPath();ctx.fillStyle='#2D9CDB';ctx.arc(x,y,3,0,Math.PI*2);ctx.fill();
  });
  // X labels
  ctx.fillStyle='#475569';ctx.font='10px Inter,sans-serif';ctx.textAlign='center';
  ['Mai','Juin','Juil','Août','Sep','Oct','Nov','Déc','Jan','Fév','Mar','Avr'].forEach((m,i)=>{
    if(i%2===0)ctx.fillText(m,pad+(w-2*pad)*i/(data.length-1),h-10);
  });
};

let resizeObs;
onMounted(async()=>{
  await fetchDashboard();
  setTimeout(drawChart,100);
  resizeObs=new ResizeObserver(()=>drawChart());
  if(chartCanvas.value)resizeObs.observe(chartCanvas.value.parentElement);
});
onUnmounted(()=>{ if(resizeObs)resizeObs.disconnect(); });
watch(selectedPeriod, ()=>drawChart());
</script>

<style scoped>
.dash-page { display:flex;flex-direction:column;gap:32px;padding:0 0 48px; }

/* Header */
.dash-header { display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px; }
.dash-eyebrow { display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:500;text-transform:uppercase;letter-spacing:.08em;color:var(--miwa-400);margin-bottom:8px; }
.dash-dot { width:6px;height:6px;border-radius:50%;background:var(--miwa-500);box-shadow:0 0 6px var(--miwa-500);animation:pulse-dot 2s infinite; }
.dash-title { font-size:30px;font-weight:700;color:var(--neutral-100);letter-spacing:-0.02em;line-height:1.1; }
.dash-sub { font-size:14px;color:var(--neutral-500);margin-top:6px; }
.dash-actions { display:flex;align-items:center;gap:10px; }

/* Buttons */
.btn-icon { width:38px;height:38px;border-radius:var(--radius-md);border:1px solid var(--border-default);background:var(--surface-raised);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default); }
.btn-icon:hover { border-color:var(--border-hover);color:var(--neutral-200); }
.btn-icon.spin { animation:spin .6s linear infinite; }
.btn-primary { display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:var(--radius-md);background:linear-gradient(135deg,var(--miwa-500),var(--miwa-600));color:#fff;font-size:14px;font-weight:500;border:none;cursor:pointer;transition:all var(--transition-default); }
.btn-primary:hover { background:linear-gradient(135deg,var(--miwa-400),var(--miwa-500));box-shadow:0 4px 16px rgba(45,156,219,0.3); }
.btn-ghost { display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:500;color:var(--miwa-400);background:none;border:none;cursor:pointer;transition:color var(--transition-default); }
.btn-ghost:hover { color:var(--miwa-300); }

/* KPI Grid */
.kpi-grid { display:grid;grid-template-columns:repeat(4,1fr);gap:16px; }
@media(max-width:1100px){.kpi-grid{grid-template-columns:repeat(2,1fr);}}
@media(max-width:640px){.kpi-grid{grid-template-columns:1fr;}}

/* Charts */
.charts-row { display:grid;grid-template-columns:1fr 320px;gap:16px; }
@media(max-width:1000px){.charts-row{grid-template-columns:1fr;}}
.chart-card { background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden; }
.chart-card-header { display:flex;align-items:flex-start;justify-content:space-between;padding:24px 24px 16px; }
.card-title { font-size:16px;font-weight:600;color:var(--neutral-200); }
.card-sub { font-size:13px;color:var(--neutral-500);margin-top:4px; }
.mb-6 { margin-bottom:24px; }
.period-tabs { display:flex;gap:2px;background:var(--surface-base);border:1px solid var(--border-default);border-radius:var(--radius-md);padding:4px; }
.period-btn { padding:4px 12px;border-radius:6px;font-size:12px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:all var(--transition-default); }
.period-btn.active { background:rgba(45,156,219,0.12);color:var(--miwa-400); }
.period-btn:hover:not(.active) { color:var(--neutral-200); }
.chart-wrap { height:240px;padding:0 24px; }
.chart-wrap canvas { width:100%;height:100%; }
.chart-legend { display:flex;align-items:center;gap:8px;padding:12px 24px 20px;border-top:1px solid var(--border-default); }
.legend-dot { width:8px;height:8px;border-radius:50%;flex-shrink:0; }
.legend-label { font-size:12px;color:var(--neutral-500); }
.legend-value { font-size:12px;font-weight:600;color:var(--success);margin-left:auto; }

/* NPS */
.nps-card { padding:24px;display:flex;flex-direction:column; }
.nps-ring-wrap { position:relative;width:140px;height:140px;margin:0 auto 24px; }
.nps-svg { width:100%;height:100%; }
.nps-center { position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center; }
.nps-score { font-size:36px;font-weight:700;color:#fff;line-height:1; }
.nps-label { font-size:10px;font-weight:600;letter-spacing:.08em;color:var(--success);margin-top:4px; }
.nps-stats { display:flex;align-items:center;gap:0;border-top:1px solid var(--border-default);padding-top:20px;margin-top:auto; }
.nps-stat { flex:1;text-align:center; }
.nps-stat-label { font-size:10px;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);margin-bottom:4px; }
.nps-stat-val { font-size:18px;font-weight:600;color:var(--neutral-200); }
.nps-stat-val span { font-size:12px;color:var(--neutral-500); }
.nps-divider { width:1px;height:36px;background:var(--border-default); }

/* Bottom */
.bottom-row { display:grid;grid-template-columns:1fr 320px;gap:16px; }
@media(max-width:1000px){.bottom-row{grid-template-columns:1fr;}}
.table-card { display:flex;flex-direction:column; }
.table-header { display:flex;align-items:flex-start;justify-content:space-between;padding:24px;border-bottom:1px solid var(--border-default); }
.table-loading { padding:20px 24px;display:flex;flex-direction:column;gap:16px; }
.skel-row { display:flex;align-items:center;gap:12px; }
.skel-avatar { width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,0.05);flex-shrink:0;animation:shimmer 1.5s infinite; }
.skel-lines { display:flex;flex-direction:column;gap:8px; }
.skel-line { height:10px;border-radius:4px;background:rgba(255,255,255,0.05);animation:shimmer 1.5s infinite; }
.w-32 { width:128px; } .w-20 { width:80px; }
.data-table { width:100%;border-collapse:collapse; }
.data-table th { padding:10px 24px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);text-align:left;border-bottom:1px solid var(--border-default); }
.data-table tbody tr { transition:background var(--transition-fast); }
.data-table tbody tr:hover { background:rgba(255,255,255,0.02); }
.data-table td { padding:14px 24px;font-size:13px;color:var(--neutral-200);border-bottom:1px solid rgba(255,255,255,0.04); }
.user-cell { display:flex;align-items:center;gap:10px; }
.user-avatar { width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,var(--miwa-500),var(--miwa-700));display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;color:#fff;flex-shrink:0; }
.muted { color:var(--neutral-500)!important; }
.badge { display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:var(--radius-full);font-size:12px;font-weight:500; }
.badge-dot { width:5px;height:5px;border-radius:50%;flex-shrink:0; }
.badge-success { background:var(--success-light);color:var(--success); }
.badge-success .badge-dot { background:var(--success); }
.badge-info { background:var(--info-light);color:var(--info); }
.badge-info .badge-dot { background:var(--info); }
.empty-state { padding:48px 24px;display:flex;flex-direction:column;align-items:center;gap:12px;color:var(--neutral-500);font-size:14px; }
.empty-icon { opacity:.4; }

/* Right col */
.right-col { display:flex;flex-direction:column;gap:16px; }
.actions-card { padding:24px; }
.actions-list { display:flex;flex-direction:column;gap:6px; }
.action-btn { width:100%;display:flex;align-items:center;gap:12px;padding:12px;border-radius:var(--radius-lg);border:1px solid var(--border-default);background:rgba(255,255,255,0.02);cursor:pointer;transition:all var(--transition-default);text-align:left; }
.action-btn:hover { background:rgba(255,255,255,0.05);border-color:var(--border-hover);transform:translateX(2px); }
.action-icon { width:36px;height:36px;border-radius:var(--radius-md);background:rgba(45,156,219,0.1);color:var(--miwa-400);display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:background var(--transition-default); }
.action-btn:hover .action-icon { background:rgba(45,156,219,0.18); }
.action-text { flex:1;min-width:0; }
.action-label { font-size:13px;font-weight:500;color:var(--neutral-200);margin-bottom:2px; }
.action-desc { font-size:11px;color:var(--neutral-500); }
.action-arrow { color:var(--neutral-600);transition:transform var(--transition-default),color var(--transition-default); }
.action-btn:hover .action-arrow { color:var(--miwa-400);transform:translateX(3px); }

/* AI Card */
.ai-card { background:linear-gradient(135deg,rgba(45,156,219,0.06),rgba(16,185,129,0.04));border:1px solid rgba(45,156,219,0.15);border-radius:var(--radius-xl);padding:20px; }
.ai-badge { display:inline-flex;align-items:center;gap:6px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--miwa-400);background:rgba(45,156,219,0.1);padding:4px 10px;border-radius:var(--radius-full);margin-bottom:12px; }
.ai-text { font-size:13px;color:var(--neutral-400);line-height:1.65;margin-bottom:14px; }
.ai-text strong { color:var(--neutral-200); }
.ai-highlight { color:var(--miwa-400)!important; }
.ai-link { display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:500;color:var(--miwa-400);background:none;border:none;cursor:pointer;transition:color var(--transition-default); }
.ai-link:hover { color:var(--miwa-300); }

@keyframes spin { to { transform:rotate(360deg); } }
@keyframes shimmer { 0%{background-position:-200% 0} 100%{background-position:200% 0} }
@keyframes pulse-dot { 0%,100%{opacity:1} 50%{opacity:.4} }
</style>
