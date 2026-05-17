<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Analytiques</div>
        <h1 class="page-title">Analytiques</h1>
        <p class="page-sub">Insights détaillés sur l'activité de la plateforme</p>
      </div>
      <div class="period-tabs">
        <button v-for="r in ranges" :key="r.value" @click="range=r.value"
          class="period-btn" :class="{active:range===r.value}">{{ r.label }}</button>
      </div>
    </div>

    <!-- Overview KPIs -->
    <div class="kpi-row">
      <div class="kpi-card" v-for="s in overviewStats" :key="s.label" :style="{'--c':s.color,'--crgb':s.rgb}">
        <div class="kpi-top">
          <div class="kpi-icon"><component :is="s.icon" :size="18"/></div>
          <span class="kpi-delta" :class="s.up?'up':'down'">
            <TrendingUp v-if="s.up" :size="12"/>
            <TrendingDown v-else :size="12"/>
            {{ s.delta }}
          </span>
        </div>
        <p class="kpi-value">{{ s.value }}</p>
        <p class="kpi-label">{{ s.label }}</p>
        <div class="kpi-bar-track">
          <div class="kpi-bar-fill" :style="{width:s.pct+'%'}"/>
        </div>
      </div>
    </div>

    <!-- Charts Row -->
    <div class="charts-row">
      <!-- Revenue by destination -->
      <div class="chart-card">
        <div class="chart-card-head">
          <h3 class="card-title">Revenus par destination</h3>
          <p class="card-sub">Top 5 destinations</p>
        </div>
        <div class="dest-bars">
          <div v-for="(d,i) in revenueData" :key="d.dest" class="dest-bar-row">
            <span class="dest-rank" :class="i<3?'top':''">#{{ i+1 }}</span>
            <span class="dest-name">{{ d.dest }}</span>
            <div class="bar-track">
              <div class="bar-fill" :style="{width:(d.amount/42500*100)+'%',opacity:0.5+(d.amount/42500*0.5)}"/>
            </div>
            <span class="dest-amount">€{{ d.amount.toLocaleString() }}</span>
          </div>
        </div>
      </div>

      <!-- Conversion Funnel -->
      <div class="chart-card">
        <div class="chart-card-head">
          <h3 class="card-title">Tunnel de conversion</h3>
          <p class="card-sub">Parcours utilisateur</p>
        </div>
        <div class="funnel-wrap">
          <div v-for="(step,i) in funnel" :key="step.stage" class="funnel-step">
            <div class="funnel-bar-wrap">
              <div class="funnel-bar" :style="{height:(step.count/funnel[0].count*160)+'px'}">
                <div class="funnel-tooltip">{{ step.pct }}%</div>
              </div>
            </div>
            <span class="funnel-count">{{ step.count.toLocaleString() }}</span>
            <span class="funnel-label">{{ step.stage }}</span>
            <div v-if="i<funnel.length-1" class="funnel-arrow">
              <ChevronRight :size="12"/>
              <span>{{ Math.round(funnel[i+1].count/step.count*100) }}%</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Top Experiences Table -->
    <div class="table-card">
      <div class="table-head-row">
        <div>
          <h3 class="card-title">Top expériences</h3>
          <p class="card-sub">Classées par réservations</p>
        </div>
        <button class="btn-ghost">Voir tout <ChevronRight :size="13"/></button>
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th>#</th>
            <th>Expérience</th>
            <th>Réservations</th>
            <th>Revenus</th>
            <th>Taux</th>
            <th>Note</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(exp,idx) in topExps" :key="exp.name" class="table-row">
            <td>
              <span class="rank-badge" :class="idx<3?'top':''">{{ idx+1 }}</span>
            </td>
            <td>
              <div class="exp-name">
                <span class="exp-emoji">{{ exp.emoji }}</span>
                {{ exp.name }}
              </div>
            </td>
            <td><span class="metric">{{ exp.bookings }}</span></td>
            <td><span class="metric-green">€{{ exp.revenue.toLocaleString() }}</span></td>
            <td>
              <div class="progress-wrap">
                <div class="progress-bar" :style="{width:(exp.bookings/342*100)+'%'}"/>
                <span class="progress-label">{{ Math.round(exp.bookings/342*100) }}%</span>
              </div>
            </td>
            <td>
              <div class="rating">
                <Star :size="13" class="star"/>
                <span>{{ exp.rating }}</span>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { TrendingUp, TrendingDown, ChevronRight, Star, Eye, MousePointer, BarChart3, DollarSign } from 'lucide-vue-next';

const range = ref('30d');
const ranges = [{label:'7 jours',value:'7d'},{label:'30 jours',value:'30d'},{label:'90 jours',value:'90d'}];

const overviewStats = [
  { label:'Sessions totales', value:'12,847', pct:78, delta:'+18%', up:true, icon:Eye, color:'#2D9CDB', rgb:'45,156,219' },
  { label:"Taux d'engagement", value:'64.2%', pct:64, delta:'+5%', up:true, icon:MousePointer, color:'#10B981', rgb:'16,185,129' },
  { label:'Pages vues', value:'45,231', pct:85, delta:'+22%', up:true, icon:BarChart3, color:'#8B5CF6', rgb:'139,92,246' },
  { label:'Revenus totaux', value:'€137,580', pct:71, delta:'+31%', up:true, icon:DollarSign, color:'#F59E0B', rgb:'245,158,11' },
];

const revenueData = [
  {dest:'Cotonou',amount:42500},{dest:'Ouidah',amount:31800},{dest:'Porto-Novo',amount:28400},
  {dest:'Abomey',amount:19200},{dest:'Grand-Popo',amount:15600},
];
const funnel = [
  {stage:'Visiteurs',count:8540,pct:100},{stage:'Inscrits',count:2840,pct:33},
  {stage:'Actifs',count:1420,pct:17},{stage:'Payants',count:568,pct:7},
];
const topExps = [
  {name:'Pythons de Ouidah',emoji:'🐍',bookings:342,revenue:13680,rating:4.9},
  {name:'Marché Dantokpa',emoji:'🏪',bookings:298,revenue:5960,rating:4.7},
  {name:'Palais Royaux Abomey',emoji:'🏛️',bookings:267,revenue:13350,rating:4.8},
  {name:'Plage de Fidjrosse',emoji:'🏖️',bookings:245,revenue:7350,rating:4.6},
  {name:'Village Ganvié',emoji:'🚣',bookings:198,revenue:9900,rating:4.5},
];
</script>

<style scoped>
.page{display:flex;flex-direction:column;gap:24px;padding-bottom:48px;}
.page-header{display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px;}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;color:var(--miwa-400);margin-bottom:8px;}
.dot{width:6px;height:6px;border-radius:50%;background:var(--miwa-500);box-shadow:0 0 6px var(--miwa-500);animation:pulse-dot 2s infinite;}
.page-title{font-size:28px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em;}
.page-sub{font-size:13px;color:var(--neutral-500);margin-top:4px;}
.period-tabs{display:flex;gap:4px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:4px;align-self:flex-start;}
.period-btn{padding:6px 16px;border-radius:var(--radius-md);font-size:12px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:all var(--transition-default);}
.period-btn:hover{color:var(--neutral-200);}
.period-btn.active{background:rgba(45,156,219,.12);color:var(--miwa-400);}

/* KPI Row */
.kpi-row{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;}
@media(max-width:900px){.kpi-row{grid-template-columns:repeat(2,1fr);}}
.kpi-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);padding:20px;transition:all var(--transition-slow);}
.kpi-card:hover{border-color:rgba(var(--crgb),.3);box-shadow:0 0 24px rgba(var(--crgb),.08);transform:translateY(-2px);}
.kpi-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;}
.kpi-icon{width:36px;height:36px;border-radius:var(--radius-md);background:rgba(var(--crgb),.1);border:1px solid rgba(var(--crgb),.15);display:flex;align-items:center;justify-content:center;color:var(--c);}
.kpi-delta{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:600;padding:2px 8px;border-radius:var(--radius-full);}
.kpi-delta.up{color:var(--success);background:var(--success-light);}
.kpi-delta.down{color:var(--error);background:var(--error-light);}
.kpi-value{font-size:26px;font-weight:700;color:var(--neutral-100);letter-spacing:-.02em;margin-bottom:4px;}
.kpi-label{font-size:12px;color:var(--neutral-500);margin-bottom:12px;}
.kpi-bar-track{height:4px;background:rgba(255,255,255,.05);border-radius:var(--radius-full);overflow:hidden;}
.kpi-bar-fill{height:100%;background:var(--c);border-radius:var(--radius-full);box-shadow:0 0 8px rgba(var(--crgb),.4);transition:width 1s ease;}

/* Charts row */
.charts-row{display:grid;grid-template-columns:1fr 1fr;gap:16px;}
@media(max-width:900px){.charts-row{grid-template-columns:1fr;}}
.chart-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);padding:24px;}
.chart-card-head{margin-bottom:20px;}
.card-title{font-size:15px;font-weight:600;color:var(--neutral-200);}
.card-sub{font-size:12px;color:var(--neutral-500);margin-top:3px;}

/* Dest bars */
.dest-bars{display:flex;flex-direction:column;gap:14px;}
.dest-bar-row{display:flex;align-items:center;gap:12px;}
.dest-rank{font-size:11px;font-weight:700;color:var(--neutral-600);width:20px;text-align:center;flex-shrink:0;}
.dest-rank.top{color:var(--miwa-400);}
.dest-name{font-size:13px;color:var(--neutral-300);width:90px;flex-shrink:0;}
.bar-track{flex:1;height:10px;background:rgba(255,255,255,.04);border-radius:var(--radius-full);overflow:hidden;}
.bar-fill{height:100%;background:linear-gradient(90deg,var(--miwa-600),var(--miwa-400));border-radius:var(--radius-full);transition:width .8s ease;}
.dest-amount{font-size:12px;font-weight:600;color:var(--neutral-200);width:70px;text-align:right;flex-shrink:0;}

/* Funnel */
.funnel-wrap{display:flex;align-items:flex-end;justify-content:space-around;gap:8px;height:220px;position:relative;}
.funnel-step{display:flex;flex-direction:column;align-items:center;gap:6px;position:relative;}
.funnel-bar-wrap{display:flex;align-items:flex-end;height:160px;}
.funnel-bar{width:56px;background:linear-gradient(180deg,var(--miwa-500),var(--miwa-700));border-radius:var(--radius-md) var(--radius-md) 0 0;position:relative;cursor:pointer;transition:opacity var(--transition-default);}
.funnel-bar:hover{opacity:.85;}
.funnel-tooltip{position:absolute;top:-28px;left:50%;transform:translateX(-50%);background:var(--surface-overlay);border:1px solid var(--border-default);border-radius:var(--radius-sm);padding:2px 8px;font-size:11px;color:var(--neutral-200);white-space:nowrap;opacity:0;transition:opacity var(--transition-default);pointer-events:none;}
.funnel-bar:hover .funnel-tooltip{opacity:1;}
.funnel-count{font-size:13px;font-weight:600;color:var(--neutral-200);}
.funnel-label{font-size:11px;color:var(--neutral-500);}
.funnel-arrow{position:absolute;right:-20px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:2px;color:var(--neutral-600);font-size:10px;}

/* Table */
.table-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden;}
.table-head-row{display:flex;align-items:flex-start;justify-content:space-between;padding:20px 24px;border-bottom:1px solid var(--border-default);}
.btn-ghost{display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:500;color:var(--miwa-400);background:none;border:none;cursor:pointer;transition:color var(--transition-default);}
.btn-ghost:hover{color:var(--miwa-300);}
.data-table{width:100%;border-collapse:collapse;}
.data-table th{padding:10px 20px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);text-align:left;border-bottom:1px solid var(--border-default);}
.table-row{transition:background var(--transition-fast);}
.table-row:hover{background:rgba(255,255,255,.025);}
.data-table td{padding:14px 20px;font-size:13px;color:var(--neutral-300);border-bottom:1px solid rgba(255,255,255,.04);}
.rank-badge{display:inline-flex;width:26px;height:26px;align-items:center;justify-content:center;border-radius:50%;font-size:12px;font-weight:700;color:var(--neutral-500);background:rgba(255,255,255,.04);}
.rank-badge.top{color:var(--miwa-400);background:rgba(45,156,219,.1);}
.exp-name{display:inline-flex;align-items:center;gap:10px;}
.exp-emoji{font-size:18px;}
.metric{font-weight:600;color:var(--neutral-200);}
.metric-green{font-weight:600;color:var(--success);}
.progress-wrap{display:flex;align-items:center;gap:8px;}
.progress-bar{height:6px;background:linear-gradient(90deg,var(--miwa-600),var(--miwa-400));border-radius:var(--radius-full);min-width:4px;}
.progress-label{font-size:11px;color:var(--neutral-500);}
.rating{display:inline-flex;align-items:center;gap:5px;font-size:13px;font-weight:600;color:var(--neutral-200);}
.star{color:#F59E0B;fill:#F59E0B;}
@keyframes pulse-dot{0%,100%{opacity:1}50%{opacity:.4}}
</style>
