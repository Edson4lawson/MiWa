import { createRouter, createWebHistory } from 'vue-router';
import Home from '../views/Home.vue';
import HomeView from '../views/HomeView.vue';
import Destination from '../views/Destination.vue';
import Experience from '../views/Experience.vue';
import PersonalizeTrip from '../views/PersonalizeTrip.vue';
import Checkout from '../views/Checkout.vue';
import Onboarding from '../views/Onboarding.vue';
import Planning from '../views/Planning.vue';
import Apropos from '../views/Apropos.vue';
import MyTrips from '../views/MyTrips.vue';
import Profile from '../views/Profile.vue';
import Login from '../views/Login.vue';
import Register from '../views/Register.vue';

// Admin - unified imports
import AdminLogin from '../views/AdminLogin.vue';
import AdminLayout from '../layouts/AdminLayout.vue';

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: { title: 'MiWa - Accueil' }
  },
  {
    path: '/home-view',
    name: 'HomeView',
    component: HomeView,
    meta: { title: 'MiWa - Accueil Vue' }
  },
  {
    path: '/personalize-trip',
    name: 'PersonalizeTrip',
    component: PersonalizeTrip,
    meta: { title: 'Miwa - Personnaliser votre voyage' }
  },
  {
    path: '/destination',
    name: 'Destination',
    component: Destination,
    meta: { title: 'Miwa - Destination Bénin' }
  },
  {
    path: '/experience',
    name: 'Experience',
    component: Experience,
    meta: { title: 'Miwa - Créer mon expérience' }
  },
  {
    path: '/checkout',
    name: 'Checkout',
    component: Checkout,
    meta: { title: 'Miwa - Finaliser réservation' }
  },
  {
    path: '/onboarding',
    name: 'Onboarding',
    component: Onboarding,
    meta: { title: 'Miwa - Bienvenue' }
  },
  {
    path: '/planning',
    name: 'Planning',
    component: Planning,
    meta: { title: 'Miwa - Mes voyages' }
  },
  {
    path: '/apropos',
    name: 'Apropos',
    component: Apropos,
    meta: { title: 'Miwa - À propos' }
  },
  {
    path: '/my-trips',
    name: 'MyTrips',
    component: MyTrips,
    meta: { title: 'Miwa - Mes Voyages' }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: { title: 'Miwa - Mon Profil' }
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { title: 'Miwa - Connexion' }
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: { title: 'Miwa - Inscription' }
  },

  // Admin Login (standalone, no layout)
  {
    path: '/admin/login',
    name: 'AdminLogin',
    component: AdminLogin,
    meta: { title: 'Miwa Admin - Connexion' }
  },

  // Admin Dashboard — unified layout with lazy-loaded children
  {
    path: '/admin',
    component: AdminLayout,
    redirect: '/admin/dashboard',
    meta: { requiresAdmin: true },
    children: [
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('../views/admin/DashboardView.vue'),
        meta: { title: 'Miwa Admin - Tableau de bord' }
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('../views/admin/UsersView.vue'),
        meta: { title: 'Miwa Admin - Membres' }
      },
      {
        path: 'itineraries',
        name: 'AdminItineraries',
        component: () => import('../views/admin/ItinerariesView.vue'),
        meta: { title: 'Miwa Admin - Itinéraires IA' }
      },
      {
        path: 'reservations',
        name: 'AdminReservations',
        component: () => import('../views/admin/ReservationsView.vue'),
        meta: { title: 'Miwa Admin - Réservations' }
      },
      {
        path: 'reviews',
        name: 'AdminReviews',
        component: () => import('../views/admin/ReviewsView.vue'),
        meta: { title: 'Miwa Admin - Avis' }
      },
      {
        path: 'analytics',
        name: 'AdminAnalytics',
        component: () => import('../views/admin/AnalyticsView.vue'),
        meta: { title: 'Miwa Admin - Analytiques' }
      },
      {
        path: 'settings',
        name: 'AdminSettings',
        component: () => import('../views/admin/SettingsView.vue'),
        meta: { title: 'Miwa Admin - Paramètres' }
      },
    ]
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    } else {
      return { top: 0, behavior: 'smooth' };
    }
  }
});

// Route guard
router.beforeEach((to, from, next) => {
  // Admin auth check
  if (to.matched.some(r => r.meta.requiresAdmin)) {
    const token = localStorage.getItem('admin_token');
    if (!token) {
      next('/admin/login');
      return;
    }
  }

  document.title = to.meta.title || 'Miwa - Voyages d\'Exception';
  next();
});

export default router;
