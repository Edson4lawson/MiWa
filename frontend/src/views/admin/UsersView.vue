<template>
  <div class="page">
    <!-- Header -->
    <div class="page-header">
      <div>
        <div class="eyebrow"><span class="dot"/>Membres</div>
        <h1 class="page-title">Membres</h1>
        <p class="page-sub">Gestion des comptes utilisateurs</p>
      </div>
      <div class="header-actions">
        <button class="btn-secondary" @click="exportCSV"><Download :size="15"/>Exporter CSV</button>
        <button class="btn-primary"><UserPlus :size="15"/>Nouveau membre</button>
      </div>
    </div>

    <!-- Stats -->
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
        <input v-model="search" type="text" placeholder="Rechercher un membre..." class="search-input"/>
      </div>
      <select v-model="filterRole" class="role-select">
        <option value="">Tous les rôles</option>
        <option value="admin">Admin</option>
        <option value="user">Utilisateur</option>
      </select>
    </div>

    <!-- Table -->
    <div class="table-card">
      <div v-if="loading" class="loading-rows">
        <div v-for="n in 5" :key="n" class="skel-row">
          <div class="skel-avatar"/>
          <div class="skel-lines"><div class="skel-line w-36"/><div class="skel-line w-48"/></div>
          <div class="skel-line w-20"/>
          <div class="skel-line w-16"/>
        </div>
      </div>
      <table v-else-if="filteredUsers.length" class="data-table">
        <thead>
          <tr>
            <th>Membre</th><th>Rôle</th><th>Voyages</th><th>Inscription</th><th>Statut</th><th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in filteredUsers" :key="user.id" class="table-row">
            <td>
              <div class="user-cell">
                <div class="avatar" :style="{background: avatarColor(user.name)}">{{ initials(user.name) }}</div>
                <div>
                  <p class="user-name">{{ user.name }}</p>
                  <p class="user-email">{{ user.email }}</p>
                </div>
              </div>
            </td>
            <td><span class="badge" :class="user.role==='admin'?'badge-primary':'badge-default'">{{ user.role }}</span></td>
            <td class="muted">{{ user.trips || 0 }}</td>
            <td class="muted">{{ user.joinDate }}</td>
            <td><span class="badge badge-success"><span class="bdot"/>Actif</span></td>
            <td>
              <div class="row-actions">
                <button class="icon-btn" @click="startEdit(user)" title="Modifier"><Pencil :size="13"/></button>
                <button class="icon-btn danger" title="Supprimer"><Trash2 :size="13"/></button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-else class="empty-state"><Users :size="36" class="empty-icon"/><p>Aucun membre trouvé</p></div>
    </div>

    <!-- Edit Modal -->
    <Teleport to="body">
      <div v-if="editingUser" class="modal-overlay" @click.self="editingUser=null">
        <div class="modal">
          <div class="modal-header">
            <h3 class="modal-title">Modifier {{ editingUser.name }}</h3>
            <button class="modal-close" @click="editingUser=null"><X :size="16"/></button>
          </div>
          <div class="modal-body">
            <div class="form-group">
              <label>Nom complet</label>
              <input v-model="editForm.name" class="form-input" type="text"/>
            </div>
            <div class="form-group">
              <label>Email</label>
              <input v-model="editForm.email" class="form-input" type="email"/>
            </div>
            <div class="form-group">
              <label>Rôle</label>
              <select v-model="editForm.role" class="form-input">
                <option value="user">Utilisateur</option>
                <option value="admin">Administrateur</option>
              </select>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn-secondary" @click="editingUser=null">Annuler</button>
            <button class="btn-primary" :disabled="saving" @click="saveUser">
              <span v-if="saving">Enregistrement...</span>
              <span v-else>Enregistrer</span>
            </button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { Download, Search, UserPlus, Users, Pencil, Trash2, X, UserCheck, UserX, Shield } from 'lucide-vue-next';
import { api } from '../../services/api';

const search = ref('');
const filterRole = ref('');
const loading = ref(true);
const users = ref([]);
const editingUser = ref(null);
const saving = ref(false);
const editForm = ref({});

const stats = ref([
  { label:'Total membres', value:'—', trend:'+12%', icon:Users, color:'#2D9CDB', rgb:'45,156,219' },
  { label:'Actifs', value:'—', trend:'78%', icon:UserCheck, color:'#10B981', rgb:'16,185,129' },
  { label:'Nouveaux (30j)', value:'142', trend:'+8%', icon:UserPlus, color:'#8B5CF6', rgb:'139,92,246' },
  { label:'Admins', value:'—', trend:'', icon:Shield, color:'#F59E0B', rgb:'245,158,11' },
]);

const filteredUsers = computed(() => users.value.filter(u => {
  const q = search.value.toLowerCase();
  const ms = !q || u.name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q);
  const mr = !filterRole.value || u.role === filterRole.value;
  return ms && mr;
}));

const colors = ['#2D9CDB','#10B981','#8B5CF6','#F59E0B','#EF4444','#06B6D4','#EC4899'];
const avatarColor = n => colors[n.charCodeAt(0) % colors.length];
const initials = n => n.split(' ').map(w=>w[0]).slice(0,2).join('').toUpperCase();

const startEdit = user => { editingUser.value = user; editForm.value = {...user}; };
const saveUser = async () => {
  saving.value = true;
  try {
    await api.put(`/admin/users/${editingUser.value.id}`, editForm.value);
    const idx = users.value.findIndex(u=>u.id===editingUser.value.id);
    if(idx!==-1) users.value[idx]={...users.value[idx],...editForm.value};
    editingUser.value = null;
  } catch(e){ console.error(e); }
  finally { saving.value=false; }
};

const exportCSV = () => {
  const h=['ID','Nom','Email','Role','Voyages','Inscription'];
  const r=users.value.map(u=>[u.id,u.name,u.email,u.role,u.trips,u.joinDate]);
  const c=[h,...r].map(e=>e.join(',')).join('\n');
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([c],{type:'text/csv'}));
  a.download='miwa-users.csv'; a.click();
};

onMounted(async()=>{
  try {
    const data = await api.get('/admin/users');
    if(data){ users.value=data.data||data; stats.value[0].value=String(data.total||users.value.length); stats.value[1].value=String(users.value.filter(u=>u.status==='Actif').length||users.value.length); stats.value[3].value=String(users.value.filter(u=>u.role==='admin').length); }
  } catch(e){ console.error(e); }
  finally { loading.value=false; }
});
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
.btn-primary:hover{box-shadow:0 4px 16px rgba(45,156,219,0.3);transform:translateY(-1px);}
.btn-primary:disabled{opacity:.6;cursor:not-allowed;transform:none;}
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
.role-select{height:40px;background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-lg);padding:0 16px;font-size:13px;color:var(--neutral-300);outline:none;cursor:pointer;}
.table-card{background:var(--surface-raised);border:1px solid var(--border-default);border-radius:var(--radius-xl);overflow:hidden;}
.loading-rows{padding:20px;display:flex;flex-direction:column;gap:16px;}
.skel-row{display:flex;align-items:center;gap:14px;}
.skel-avatar{width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.05);flex-shrink:0;}
.skel-lines{display:flex;flex-direction:column;gap:8px;flex:1;}
.skel-line{height:10px;border-radius:4px;background:rgba(255,255,255,.05);}
.w-36{width:144px;}.w-48{width:192px;}.w-20{width:80px;}.w-16{width:64px;}
.data-table{width:100%;border-collapse:collapse;}
.data-table th{padding:12px 20px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.06em;color:var(--neutral-500);text-align:left;border-bottom:1px solid var(--border-default);background:rgba(255,255,255,.01);}
.table-row{transition:background var(--transition-fast);}
.table-row:hover{background:rgba(255,255,255,.025);}
.data-table td{padding:16px 20px;font-size:13px;color:var(--neutral-300);border-bottom:1px solid rgba(255,255,255,.04);}
.user-cell{display:flex;align-items:center;gap:12px;}
.avatar{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;color:#fff;flex-shrink:0;}
.user-name{font-size:13px;font-weight:500;color:var(--neutral-200);margin-bottom:2px;}
.user-email{font-size:11px;color:var(--neutral-600);}
.muted{color:var(--neutral-500)!important;}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 10px;border-radius:var(--radius-full);font-size:12px;font-weight:500;}
.bdot{width:5px;height:5px;border-radius:50%;flex-shrink:0;}
.badge-success{background:var(--success-light);color:var(--success);}.badge-success .bdot{background:var(--success);}
.badge-primary{background:rgba(45,156,219,.12);color:var(--miwa-400);}
.badge-default{background:rgba(255,255,255,.06);color:var(--neutral-400);}
.row-actions{display:flex;gap:4px;opacity:0;transition:opacity var(--transition-default);}
.table-row:hover .row-actions{opacity:1;}
.icon-btn{width:30px;height:30px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default);}
.icon-btn:hover{background:rgba(255,255,255,.08);color:var(--neutral-200);}
.icon-btn.danger:hover{background:var(--error-light);border-color:var(--error-border);color:var(--error);}
.empty-state{padding:60px 24px;display:flex;flex-direction:column;align-items:center;gap:12px;color:var(--neutral-500);font-size:14px;}
.empty-icon{opacity:.3;}
/* Modal */
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.6);backdrop-filter:blur(4px);z-index:100;display:flex;align-items:center;justify-content:center;padding:20px;}
.modal{background:var(--surface-overlay);border:1px solid var(--border-default);border-radius:var(--radius-xl);width:100%;max-width:440px;box-shadow:var(--shadow-xl);}
.modal-header{display:flex;align-items:center;justify-content:space-between;padding:20px 24px;border-bottom:1px solid var(--border-default);}
.modal-title{font-size:16px;font-weight:600;color:var(--neutral-200);}
.modal-close{width:32px;height:32px;border-radius:var(--radius-md);background:none;border:1px solid var(--border-default);color:var(--neutral-400);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all var(--transition-default);}
.modal-close:hover{background:var(--error-light);border-color:var(--error-border);color:var(--error);}
.modal-body{padding:24px;display:flex;flex-direction:column;gap:16px;}
.form-group{display:flex;flex-direction:column;gap:6px;}
.form-group label{font-size:12px;font-weight:500;color:var(--neutral-400);text-transform:uppercase;letter-spacing:.04em;}
.form-input{height:40px;background:var(--surface-base);border:1px solid var(--border-default);border-radius:var(--radius-md);padding:0 14px;font-size:13px;color:var(--neutral-200);outline:none;transition:border-color var(--transition-default);width:100%;}
.form-input:focus{border-color:var(--border-focus);}
.modal-footer{display:flex;justify-content:flex-end;gap:10px;padding:16px 24px;border-top:1px solid var(--border-default);}
@keyframes pulse-dot{0%,100%{opacity:1}50%{opacity:.4}}
</style>
