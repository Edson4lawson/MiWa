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

// Admin imports
import AdminLogin from '../views/AdminLogin.vue';
import AdminDashboard from '../views/AdminDashboard.vue';
import AdminLayout from '../layouts/AdminLayout.vue';
import AdminReviews from '../views/AdminReviews.vue';
import AdminAnalytics from '../views/AdminAnalytics.vue';
import AdminSettings from '../views/AdminSettings.vue';
import AdminUsers from '../views/AdminUsers.vue';
import AdminReservations from '../views/AdminReservations.vue';
import AdminItineraries from '../views/AdminItineraries.vue';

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
  // Admin routes
  {
    path: '/admin/login',
    name: 'AdminLogin',
    component: AdminLogin,
    meta: { title: 'Miwa Admin - Connexion' }
  },
  {
    path: '/admin/dashboard',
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
    path: '/admin/users',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminUsers,
        meta: { title: 'Miwa Admin - Explorateurs' }
      }
    ]
  },
  {
    path: '/admin/reservations',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminReservations,
        meta: { title: 'Miwa Admin - Réservations' }
      }
    ]
  },
  {
    path: '/admin/itineraries',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminItineraries,
        meta: { title: 'Miwa Admin - Itinéraires' }
      }
    ]
  },
  {
    path: '/admin/reviews',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminReviews,
        meta: { title: 'Miwa Admin - Avis' }
      }
    ]
  },
  {
    path: '/admin/analytics',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminAnalytics,
        meta: { title: 'Miwa Admin - Statistiques' }
      }
    ]
  },
  {
    path: '/admin/settings',
    component: AdminLayout,
    children: [
      {
        path: '',
        component: AdminSettings,
        meta: { title: 'Miwa Admin - Paramètres' }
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
  routes,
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
  
  document.title = to.meta.title || 'Miwa - Voyages d\'Exception';
  next();
});

export default router;
