import { createRouter, createWebHistory } from 'vue-router';
import AdminLogin from '../views/AdminLogin.vue';
import AdminDashboard from '../views/AdminDashboard.vue';
import AdminLayout from '../layouts/AdminLayout.vue';

const adminRoutes = [
  {
    path: '/admin/login',
    name: 'AdminLogin',
    component: AdminLogin,
    meta: { title: 'Miwa Admin - Connexion' }
  },
  {
    path: '/admin/dashboard',
    name: 'AdminDashboard',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminDashboard,
        meta: { title: 'Miwa Admin - Tableau de bord' }
      }
    ]
  },
  {
    path: '/admin',
    redirect: '/admin/dashboard'
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes: adminRoutes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    } else {
      return { top: 0, behavior: 'smooth' };
    }
  }
});

// Admin route guard
router.beforeEach((to, from, next) => {
  // Check if route requires admin authentication
  if (to.path.startsWith('/admin') && to.path !== '/admin/login') {
    const token = localStorage.getItem('admin_token');
    if (!token) {
      next('/admin/login');
      return;
    }
  }
  
  document.title = to.meta.title || 'Miwa Admin';
  next();
});

export default router;
