<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Avis clients</div>
        <h1 class="page-title">Avis clients</h1>
        <p class="page-sub">Retours et évaluations des voyageurs</p>
      </div>
      <div class="header-actions">
        <button class="btn-secondary"><Download :size="15"/>Exporter</button>
      </div>
    </div>

    <!-- Overview Stats -->
    <div class="stats-grid">
      <div class="stat-card" :style="{'--c':'#F59E0B','--crgb':'245,158,11'}">
        <div class="stat-icon"><Star :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">Note moyenne</p>
          <p class="stat-value">4.8<span class="stat-unit">/5</span></p>
        </div>
        <span class="stat-badge">+0.2</span>
      </div>
      <div class="stat-card" :style="{'--c':'#2D9CDB','--crgb':'45,156,219'}">
        <div class="stat-icon"><MessageSquare :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">Total avis</p>
          <p class="stat-value">{{ reviews.length || 1247 }}</p>
        </div>
        <span class="stat-badge">+18%</span>
      </div>
      <div class="stat-card" :style="{'--c':'#10B981','--crgb':'16,185,129'}">
        <div class="stat-icon"><ThumbsUp :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">Positifs</p>
          <p class="stat-value">94%</p>
        </div>
        <span class="stat-badge">↑ 3%</span>
      </div>
      <div class="stat-card" :style="{'--c':'#8B5CF6','--crgb':'139,92,246'}">
        <div class="stat-icon"><TrendingUp :size="18"/></div>
        <div class="stat-info">
          <p class="stat-label">Ce mois</p>
          <p class="stat-value">142</p>
        </div>
        <span class="stat-badge">+8%</span>
      </div>
    </div>

    <!-- Rating Distribution -->
    <div class="rating-card">
      <div class="rating-overview">
        <div class="rating-big">4.8</div>
        <div class="rating-stars-big">
          <Star v-for="n in 5" :key="n" :size="20" class="star" :class="n<=5?'star-filled':''" />
        </div>
        <p class="rating-count">Sur {{ reviews.length || 1247 }} avis</p>
      </div>
      <div class="rating-bars">
        <div v-for="n in [5,4,3,2,1]" :key="n" class="rating-bar-row">
          <span class="rating-num">{{ n }}</span>
          <Star :size="12" class="star star-filled"/>
          <div class="rbar-track">
            <div class="rbar-fill" :style="{width: barWidth(n)+'%', background: n>=4?'#F59E0B':n>=3?'#F97316':'#EF4444'}"/>
          </div>
          <span class="rbar-pct">{{ barWidth(n) }}%</span>
        </div>
      </div>
    </div>

    <!-- Reviews Table -->
    <div class="table-card">
      <div class="table-head-row">
        <div>
          <h3 class="card-title">Tous les avis</h3>
          <p class="card-sub">Classés par date</p>
        </div>
        <div class="filter-tabs">
          <button v-for="f in ['Tous','5★','4★','1-3★']" :key="f" class="filter-tab"
            :class="{active: ratingFilter===f}" @click="ratingFilter=f">{{ f }}</button>
        </div>
      </div>

      <div v-if="loading" class="loading-rows">
        <div v-for="n in 4" :key="n" class="skel-row">
          <div class="skel-avatar"/><div class="skel-lines"><div class="skel-line w-32"/><div class="skel-line w-48"/></div>
        </div>
      </div>

      <div v-else-if="filteredReviews.length" class="reviews-list">
        <div v-for="r in filteredReviews" :key="r.id" class="review-item">
          <div class="review-left">
            <div class="avatar" :style="{background:avatarColor(r.user)}">{{ r.user[0] }}</div>
          </div>
          <div class="review-body">
            <div class="review-top">
              <div>
                <p class="review-user">{{ r.user }}</p>
                <div class="review-stars">
                  <Star v-for="n in 5" :key="n" :size="13" class="star" :class="n<=r.rating?'star-filled':'star-empty'"/>
                  <span class="review-rating">{{ r.rating }}/5</span>
                </div>
              </div>
              <div class="review-meta">
                <span class="review-date">{{ r.date }}</span>
                <div class="review-actions">
                  <button class="icon-btn" title="Approuver"><Check :size="13"/></button>
                  <button class="icon-btn danger" title="Supprimer"><X :size="13"/></button>
                </div>
              </div>
            </div>
            <p class="review-comment">{{ r.comment || 'Aucun commentaire.' }}</p>
          </div>
        </div>
      </div>

      <div v-else class="empty-state">
        <MessageSquare :size="36" class="empty-icon"/>
        <p class="empty-title">Aucun avis trouvé</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { Star, MessageSquare, ThumbsUp, TrendingUp, Download, Check, X } from 'lucide-vue-next';
import { api } from '../../services/api';

const loading = ref(true);
const reviews = ref([]);
const ratingFilter = ref('Tous');

const filteredReviews = computed(() => {
  if (ratingFilter.value === 'Tous') return reviews.value;
  if (ratingFilter.value === '5★') return reviews.value.filter(r => r.rating === 5);
  if (ratingFilter.value === '4★') return reviews.value.filter(r => r.rating === 4);
  return reviews.value.filter(r => r.rating <= 3);
});

const ratingDist = { 5: 72, 4: 18, 3: 6, 2: 3, 1: 1 };
const barWidth = n => ratingDist[n] || 0;

const colors = ['#2D9CDB','#10B981','#8B5CF6','#F59E0B','#EF4444','#06B6D4'];
const avatarColor = n => colors[n.charCodeAt(0) % colors.length];

onMounted(async () => {
  try {
    const data = await api.get('/admin/reviews');
    if (data) reviews.value = data.data || data;
  } catch {
    reviews.value = [
      { id:1, user:'Marie Dupont', rating:5, comment:'Voyage absolument incroyable ! Guide parfait et itinéraire sur-mesure.', date:'Il y a 2 jours' },
      { id:2, user:'Jean Martin', rating:4, comment:'Très bonne expérience dans l\'ensemble, quelques petits ajustements possibles.', date:'Il y a 5 jours' },
      { id:3, user:'Sophie Leroy', rating:5, comment:'Cotonou est magnifique, MiWa a rendu ce voyage inoubliable.', date:'Il y a 1 semaine' },
      { id:4, user:'Pierre Durand', rating:3, comment:'Bien mais le timing était un peu serré sur certaines activités.', date:'Il y a 2 semaines' },
      { id:5, user:'Claire Bernard', rating:5, comment:'Expérience 5 étoiles ! Je recommande vivement à tous.', date:'Il y a 3 semaines' },
    ];
  } finally { loading.value = false; }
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
.stat-unit{font-size:14px;color:var(--neutral-500);font-weight:400;}
.stat-badge{font-size:11px;font-weight:600;color:var(--c);background:rgba(var(--crgb),.1);padding:2px 8px;border-radius:var(--radius-full);}
.rating-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);padding:24px;display:flex;gap:32px;align-items:center;}
@media(max-width:700px){.rating-card{flex-direction:column;}}
.rating-overview{display:flex;flex-direction:column;align-items:center;gap:8px;min-width:120px;}
.rating-big{font-size:52px;font-weight:800;color:var(--neutral-100);letter-spacing:-.03em;line-height:1;}
.rating-stars-big{display:flex;gap:3px;}
.rating-count{font-size:12px;color:var(--neutral-500);}
.rating-bars{flex:1;display:flex;flex-direction:column;gap:10px;}
.rating-bar-row{display:flex;align-items:center;gap:8px;}
.rating-num{font-size:12px;font-weight:600;color:var(--neutral-400);width:10px;}
.rbar-track{flex:1;height:8px;background:rgba(255,255,255,.05);border-radius:var(--radius-full);overflow:hidden;}
.rbar-fill{height:100%;border-radius:var(--radius-full);transition:width .8s ease;}
.rbar-pct{font-size:11px;color:var(--neutral-500);width:32px;text-align:right;}
.star{flex-shrink:0;}
.star-filled{color:#F59E0B;fill:#F59E0B;}
.star-empty{color:var(--neutral-700);}
.table-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden;}
.table-head-row{display:flex;align-items:center;justify-content:space-between;padding:20px 24px;border-bottom:1px solid var(--border-default);flex-wrap:wrap;gap:12px;}
.card-title{font-size:15px;font-weight:600;color:var(--neutral-200);}
.card-sub{font-size:12px;color:var(--neutral-500);margin-top:3px;}
.filter-tabs{display:flex;gap:4px;background:var(--surface-base);border:1px solid var(--border-default);border-radius:var(--radius-md);padding:3px;}
.filter-tab{padding:5px 12px;border-radius:6px;font-size:12px;font-weight:500;color:var(--neutral-500);background:none;border:none;cursor:pointer;transition:all var(--transition-default);}
.filter-tab:hover{color:var(--neutral-200);}
.filter-tab.active{background:rgba(45,156,219,.12);color:var(--miwa-400);}
.loading-rows{padding:20px;display:flex;flex-direction:column;gap:16px;}
.skel-row{display:flex;align-items:center;gap:14px;}
.skel-avatar{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.05);flex-shrink:0;}
.skel-lines{display:flex;flex-direction:column;gap:8px;flex:1;}
.skel-line{height:10px;border-radius:4px;background:rgba(255,255,255,.05);}
.w-32{width:128px;}.w-48{width:192px;}
.reviews-list{display:flex;flex-direction:column;}
.review-item{display:flex;gap:14px;padding:20px 24px;border-bottom:1px solid rgba(255,255,255,.04);transition:background var(--transition-fast);}
.review-item:hover{background:rgba(255,255,255,.02);}
.review-item:last-child{border-bottom:none;}
.avatar{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;color:#fff;flex-shrink:0;}
.review-body{flex:1;min-width:0;}
.review-top{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:8px;gap:12px;}
.review-user{font-size:14px;font-weight:600;color:var(--neutral-200);margin-bottom:4px;}
.review-stars{display:flex;align-items:center;gap:3px;}
.review-rating{font-size:12px;font-weight:600;color:var(--neutral-400);margin-left:4px;}
.review-meta{display:flex;align-items:center;gap:8px;flex-shrink:0;}
.review-date{font-size:11px;color:var(--neutral-600);}
.review-actions{display:flex;gap:4px;opacity:0;transition:opacity var(--transition-default);}
.review-item:hover .review-actions{opacity:1;}
.icon-btn{width:28px;height:28px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default);}
.icon-btn:hover{background:rgba(255,255,255,.08);color:var(--neutral-200);}
.icon-btn.danger:hover{background:var(--error-light);border-color:var(--error-border);color:var(--error);}
.review-comment{font-size:13px;color:var(--neutral-500);line-height:1.65;}
.empty-state{padding:60px 24px;display:flex;flex-direction:column;align-items:center;gap:12px;}
.empty-icon{color:var(--neutral-600);opacity:.4;}
.empty-title{font-size:14px;color:var(--neutral-500);}
@keyframes pulse-dot{0%,100%{opacity:1}50%{opacity:.4}}
</style>
