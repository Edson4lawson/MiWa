<template>
  <div class="admin-dashboard-v4 animate-in fade-in slide-in-from-bottom-5 duration-1000 ease-out font-plus-jakarta px-4">
    
    <!-- Top Dashboard Header with Utility Actions -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-6 mb-8 pt-4">
      <h1 class="text-2xl font-extrabold text-slate-900 tracking-tight">Dashboard</h1>
      
      <div class="flex items-center gap-3">
        <button class="px-5 py-2.5 bg-white border border-slate-200 rounded-xl font-bold text-[12px] text-slate-500 hover:bg-slate-50 transition-all flex items-center gap-2.5 shadow-sm">
          <LayoutGrid :size="16" /> Add Widget
        </button>
        <button class="px-5 py-2.5 bg-white border border-slate-200 rounded-xl font-bold text-[12px] text-slate-500 hover:bg-slate-50 transition-all flex items-center gap-2.5 shadow-sm">
          <Download :size="16" /> Imports <ChevronDown :size="12" />
        </button>
        <button class="px-5 py-2.5 bg-miwa-emerald text-white rounded-xl font-bold text-[12px] hover:bg-emerald-600 transition-all flex items-center gap-2.5 shadow-lg shadow-miwa-emerald/20">
          <Upload :size="16" /> Exports
        </button>
      </div>
    </div>

    <!-- Main Analytics Grid -->
    <div class="grid grid-cols-1 xl:grid-cols-12 gap-8 mb-8">
      
      <!-- Most Day Active (Large Mixed Chart) -->
      <div class="xl:col-span-9">
        <div class="bg-white p-8 rounded-[24px] border border-slate-100 shadow-sm shadow-black/5 hover:shadow-xl transition-all duration-700 h-full">
           <div class="flex items-start justify-between mb-8 pb-4">
              <div>
                <p class="text-[13px] font-bold text-slate-400 mb-2 flex items-center gap-2">Most day active <ChevronDown :size="14" /></p>
                <div class="flex items-baseline gap-3">
                   <h3 class="text-3xl font-black text-slate-900">$32.209</h3>
                   <span class="text-[11px] font-black text-miwa-emerald">+22% vs last period</span>
                </div>
              </div>
              <div class="flex p-1 bg-slate-50 border border-slate-100 rounded-lg">
                 <button v-for="t in ['1D', '1W', '1M', '6M', '1Y', 'ALL']" :key="t" class="px-3 py-1.5 rounded-md text-[10px] font-black uppercase tracking-widest transition-all" :class="t === '1W' ? 'bg-white text-slate-900 shadow-sm' : 'text-slate-400 hover:text-slate-600'">{{ t }}</button>
              </div>
           </div>
           <div class="h-[380px]">
              <AdminActivityChart />
           </div>
        </div>
      </div>

      <!-- Sales Channel Card -->
      <div class="xl:col-span-3">
        <div class="bg-white p-8 rounded-[24px] border border-slate-100 shadow-sm h-full group hover:shadow-xl transition-all duration-700 relative overflow-hidden">
           <div class="flex items-center justify-between mb-10">
              <p class="text-[13px] font-bold text-slate-400 uppercase tracking-widest leading-none">Sales channel</p>
              <MoreHorizontal :size="16" class="text-slate-300" />
           </div>
           <div class="mb-10">
              <div class="flex items-baseline gap-2 mb-2">
                 <h3 class="text-2xl font-black text-slate-900 tracking-tighter">$362,194.90</h3>
                 <span class="text-[10px] font-black text-miwa-emerald px-1.5 py-0.5 bg-miwa-emerald/5 rounded-md">↑ 13%</span>
              </div>
              <div class="w-full h-1.5 bg-slate-50 rounded-full overflow-hidden flex gap-0.5 mt-4">
                 <div class="h-full bg-slate-900" style="width: 45%"></div>
                 <div class="h-full bg-miwa-emerald" style="width: 25%"></div>
                 <div class="h-full bg-miwa-rivera" style="width: 15%"></div>
                 <div class="h-full bg-slate-200" style="width: 15%"></div>
              </div>
           </div>

           <div class="grid grid-cols-2 gap-y-10 gap-x-6">
              <div v-for="c in channels" :key="c.name" class="channel-mini">
                 <div class="flex items-center gap-2 mb-2"><div class="w-2 h-0.5 rounded-full" :class="c.color"></div> <span class="text-[11px] font-bold text-slate-400">{{ c.name }}</span></div>
                 <p class="text-[14px] font-black text-slate-900 mb-0.5 leading-none">{{ c.value }}</p>
                 <span class="text-[10px] font-bold text-slate-300">{{ c.count }} deals</span>
              </div>
           </div>
        </div>
      </div>

    </div>

    <!-- Mini KPI Row -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-8">
       <div v-for="k in kpis" :key="k.label" class="bg-white p-7 rounded-[22px] border border-slate-100 shadow-sm hover:shadow-xl transition-all group overflow-hidden relative">
          <div class="flex items-center justify-between mb-8">
             <div class="w-10 h-10 bg-slate-50 rounded-xl flex items-center justify-center text-slate-900 group-hover:bg-miwa-emerald group-hover:text-white transition-all">
                <component :is="k.icon" :size="18" stroke-width="2.5" />
             </div>
             <MoreHorizontal :size="16" class="text-slate-200" />
          </div>
          <p class="text-[12px] font-bold text-slate-400 uppercase tracking-widest leading-none mb-3">{{ k.label }}</p>
          <div class="flex items-baseline gap-4 mb-4">
             <h4 class="text-2xl font-black text-slate-900 tracking-tight">{{ k.value }}</h4>
             <div :class="k.trendUp ? 'text-miwa-emerald bg-miwa-emerald/5' : 'text-red-400 bg-red-50'" class="px-2 py-0.5 rounded-md flex items-center gap-1 text-[10px] font-black uppercase">
                {{ k.trendUp ? '↑' : '↓' }} {{ k.trend }}%
             </div>
          </div>
          <div class="flex items-center justify-between text-[10px] font-bold text-slate-300 uppercase tracking-widest pt-2 border-t border-slate-50/50">
             <span>vs last period</span>
             <ArrowRight :size="10" />
          </div>
       </div>
    </div>

    <!-- Bottom Data Cluster -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8">
       
       <!-- Customer Satisfaction (Donut) -->
       <div class="lg:col-span-4">
          <div class="bg-white p-8 rounded-[24px] border border-slate-100 shadow-sm h-full group hover:shadow-xl transition-all">
             <div class="flex items-center justify-between mb-10">
                <p class="text-[13px] font-bold text-slate-400 uppercase tracking-widest leading-none">Customer satisfaction</p>
                <Maximize-2 :size="16" class="text-slate-200" />
             </div>
             <div class="relative py-10 flex justify-center">
                <!-- Circular Indicator SVG -->
                <svg viewBox="0 0 100 100" class="w-56 h-56 rotate-[-90deg]">
                  <circle cx="50" cy="50" r="40" fill="transparent" stroke="#F1F5F9" stroke-width="8" stroke-dasharray="251.2" />
                  <circle cx="50" cy="50" r="40" fill="transparent" stroke="#10B981" stroke-width="8" stroke-dasharray="251.2" stroke-dashoffset="70.36" />
                </svg>
                <div class="absolute inset-0 flex flex-col items-center justify-center pb-2">
                   <h4 class="text-4xl font-black text-slate-900 tracking-tighter">72%</h4>
                   <p class="text-[10px] font-black text-slate-300 uppercase tracking-widest mt-1">935 Reviews</p>
                </div>
             </div>
             <div class="flex justify-between border-t border-slate-50 pt-8 mt-4 overflow-hidden gap-4">
                <div v-for="s in [{label:'Satisfied', val:501, color:'bg-miwa-emerald'}, {label:'Neutral', val:297, color:'bg-slate-200'}, {label:'Dissatisfied', val: 125, color:'bg-red-300'}]" :key="s.label" class="flex flex-col items-start min-w-[33%]">
                   <div class="flex items-center gap-2 mb-1"><div :class="s.color" class="w-2.5 h-0.5 rounded-full"></div> <span class="text-[10px] font-bold text-slate-400">{{ s.label }}</span></div>
                   <p class="text-[14px] font-black text-slate-900">{{ s.val }}</p>
                </div>
             </div>
          </div>
       </div>

       <!-- Best Selling Product (Table) -->
       <div class="lg:col-span-8">
          <div class="bg-white p-8 rounded-[24px] border border-slate-100 shadow-sm h-full group hover:shadow-xl transition-all">
             <div class="flex items-center justify-between mb-10">
                <p class="text-[13px] font-bold text-slate-400 uppercase tracking-widest leading-none">Best selling itineraries</p>
                <Maximize-2 :size="16" class="text-slate-200" />
             </div>
             <div class="overflow-x-auto">
                <table class="w-full text-left">
                   <thead>
                      <tr class="text-[11px] font-black text-slate-300 uppercase tracking-widest border-b border-slate-50">
                         <th class="pb-6 w-10"><input type="checkbox" class="rounded" /></th>
                         <th class="pb-6">Plan ID</th>
                         <th class="pb-6">Itinerary</th>
                         <th class="pb-6">Revenue</th>
                         <th class="pb-6">Rating</th>
                         <th class="pb-6">Sold</th>
                      </tr>
                   </thead>
                   <tbody class="divide-y divide-slate-50">
                      <tr v-for="p in products" :key="p.id" class="hover:bg-slate-50 transition-all cursor-pointer group/row">
                         <td class="py-5"><input type="checkbox" class="rounded" /></td>
                         <td class="py-5 text-[12px] font-bold text-slate-400 uppercase tracking-widest group-hover/row:text-slate-900">#{{ p.id }}</td>
                         <td class="py-5">
                            <div class="flex items-center gap-4">
                               <div class="w-10 h-10 rounded-xl bg-slate-100 flex items-center justify-center group-hover/row:scale-110 transition-transform"><Image :size="18" class="text-slate-400" /></div>
                               <span class="text-[14px] font-black text-slate-700 tracking-tight">{{ p.name }}</span>
                            </div>
                         </td>
                         <td class="py-5 text-[14px] font-black text-slate-900">{{ p.revenue }}</td>
                         <td class="py-5">
                            <div class="flex items-center gap-1.5 font-bold text-slate-900 border-l border-slate-100 pl-4">
                               <Star :size="12" class="text-orange-400 fill-orange-400" /> {{ p.rating }}
                            </div>
                         </td>
                         <td class="py-5 text-[12px] font-bold text-slate-400">{{ p.sold }} <span class="group-hover/row:text-miwa-emerald transition-colors">sold</span></td>
                      </tr>
                   </tbody>
                </table>
             </div>
          </div>
       </div>

    </div>
  </div>
</template>

<script setup>
import { LayoutGrid, Download, ChevronDown, Upload, MoreHorizontal, Maximize2, Star, Image, ArrowRight, Eye, Users, MousePointer2, ShoppingBag } from 'lucide-vue-next';
import AdminActivityChart from '../components/admin/AdminActivityChart.vue';

const channels = [
  { name: 'Website', value: '$84,200', count: 73, color: 'bg-slate-900' },
  { name: 'Email', value: '$54,700', count: 41, color: 'bg-miwa-emerald' },
  { name: 'Referrals', value: '$112,300', count: 52, color: 'bg-miwa-rivera' },
  { name: 'Paid ads', value: '$45,900', count: 28, color: 'bg-slate-200' }
];

const kpis = [
  { label: 'Pages views', value: '12,921', icon: Eye, trend: 24, trendUp: true },
  { label: 'Visitors', value: '6,225', icon: Users, trend: 16, trendUp: true },
  { label: 'Click', value: '2,832', icon: MousePointer2, trend: 8, trendUp: false },
  { label: 'Orders', value: '8,224', icon: ShoppingBag, trend: 12, trendUp: true }
];

const products = [
  { id: 'MC1425', name: 'Bénin Mythique (7j)', revenue: '$231,271', rating: 4.8, sold: '210' },
  { id: 'AP1162', name: 'Lagunaire & Détente (4j)', revenue: '$812,112', rating: 5.0, sold: '1,4k' },
  { id: 'IP4731', name: 'Safari Pendjari (5j)', revenue: '$431,864', rating: 4.3, sold: '319' },
  { id: 'IW1201', name: 'Cœur du Bénin (3j)', revenue: '$662,929', rating: 4.5, sold: '112' }
];
</script>

<style scoped>
.scrollbar-hide::-webkit-scrollbar { display: none; }
</style>
