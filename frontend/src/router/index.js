import { createRouter, createWebHistory } from 'vue-router';
import Home from '../views/Home.vue';
import HomeView from '../views/HomeView.vue';
import Destination from '../views/Destination.vue';
import Experience from '../views/Experience.vue';
import PersonalizeTrip from '../views/PersonalizeTrip.vue';
import Checkout from '../views/Checkout.vue';
import CreateTrip from '../views/CreateTrip.vue';
import Onboarding from '../views/Onboarding.vue';
import Planning from '../views/Planning.vue';
import Apropos from '../views/Apropos.vue';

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
    meta: { title: 'MiWa - Personnaliser votre voyage' }
  },
  {
    path: '/destination',
    name: 'Destination',
    component: Destination,
    meta: { title: 'MiWa - Destination Bénin' }
  },
  {
    path: '/experience',
    name: 'Experience',
    component: Experience,
    meta: { title: 'MiWa - Créer mon expérience' }
  },
  {
    path: '/checkout',
    name: 'Checkout',
    component: Checkout,
    meta: { title: 'MiWa - Finaliser réservation' }
  },
  {
    path: '/create-trip',
    name: 'CreateTrip',
    component: CreateTrip,
    meta: { title: 'MiWa - Créer voyage' }
  },
  {
    path: '/onboarding',
    name: 'Onboarding',
    component: Onboarding,
    meta: { title: 'MiWa - Bienvenue' }
  },
  {
    path: '/planning',
    name: 'Planning',
    component: Planning,
    meta: { title: 'MiWa - Mes voyages' }
  },
  {
    path: '/apropos',
    name: 'Apropos',
    component: Apropos,
    meta: { title: 'MiWa - À propos' }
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

router.beforeEach((to, from, next) => {
  document.title = to.meta.title || 'MiWa - Voyages d\'Exception';
  next();
});

export default router;
