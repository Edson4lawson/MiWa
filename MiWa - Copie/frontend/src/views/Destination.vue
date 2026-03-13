<template>
  <div class="destination-page">
    <!-- 1️⃣ Grande Galerie Immersive (Hero) -->
    <section class="destination-hero">
      <div class="hero-content" data-aos="fade-up">
        <p class="hero-uptitle">Destination Bénin</p>
        <h1 class="hero-title">Une terre de contrastes et d'histoire</h1>
        <p class="hero-description">
          Des plages de sable fin de Grand-Popo aux mystères du Vaudou à Ouidah, 
          jusqu'aux majestueux palais d'Abomey, plongez au cœur de l'Afrique de l'Ouest.
        </p>
      </div>
    </section>

    <!-- Galerie Principale (Lieux Incontournables) -->
    <section class="gallery-section py-16 px-4 md:px-8 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <h2 class="section-title text-center" data-aos="fade-up">Lieux Incontournables 🗺️</h2>
        <div class="media-grid">
          <div 
            v-for="(item, index) in mainGallery" 
            :key="index" 
            class="media-card group" 
            data-aos="fade-up" 
            :data-aos-delay="(index % 3) * 100" 
            @click="openModal(item)"
          >
            <!-- Visuels -->
            <img v-if="item.type === 'image'" :src="item.url" class="media-visual" :alt="item.title">
            <video v-else-if="item.type === 'video'" :src="item.url" class="media-visual" autoplay muted loop playsinline></video>
            
            <!-- Overlay Info -->
            <div class="overlay">
              <h3 class="overlay-title">{{ item.title }}</h3>
              <p class="overlay-desc">Découvrir ce lieu →</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2️⃣ Section Plats du Bénin 🍲 -->
    <section class="food-section py-16 px-4 md:px-8 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <div class="section-header text-center" data-aos="fade-up">
          <h2 class="section-title">Voyage Culinaire 🍲</h2>
          <p class="section-subtitle">Découvrez les saveurs uniques de la gastronomie béninoise.</p>
        </div>
        <div class="food-grid">
          <div v-for="food in foods" :key="food.name" class="food-card glass-panel" data-aos="fade-up">
            <div class="food-img-wrapper">
              <img :src="food.image" :alt="food.name" class="food-img">
            </div>
            <div class="food-content">
              <h3>{{ food.name }}</h3>
              <p>{{ food.description }}</p>
              <button class="btn-text" @click="openModal(food)">Voir la recette & infos →</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 3️⃣ Section Culture et Traditions 🪘 -->
    <section class="culture-section py-20 px-4 md:px-8 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <div class="culture-layout">
          <div class="culture-text" data-aos="fade-right">
            <h2 class="section-title text-left">Culture & Traditions 🪘</h2>
            <p>Le Bénin est le berceau du <strong>Vaudou</strong> (Vodun), une religion riche en spiritualité, arts et rituels. De l'histoire du puissant royaume du Danhomè (Abomey) à l'héritage culturel des divinités, plongez dans une culture fascinante.</p>
            <ul class="culture-list">
              <li>✨ <strong>Berceau du Vaudou</strong> : Une spiritualité ancestrale toujours vivante</li>
              <li>👑 <strong>Royaume du Danhomè</strong> : L'épopée des rois bâtisseurs</li>
              <li>🎭 <strong>Masques Sacrés</strong> : Gelede et Zangbeto (Gardiens de la Nuit)</li>
              <li>🥁 <strong>Rythmes Traditionnels</strong> : Percussions et danses sacrées</li>
            </ul>
             <button class="btn-outline mt-6" @click="goToExperience">Expérimenter la Culture</button>
          </div>
          <div class="culture-media" data-aos="fade-left">
            <video src="../assets/culture1.mp4" autoplay muted loop playsinline class="culture-video"></video>
            <div class="glass-float">
              <strong>Plongez dans l'histoire</strong>
              <span>Héritage préservé</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4️⃣ Section Photos Thématiques 📸 -->
    <section class="photo-section py-16 px-4 md:px-8 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <h2 class="section-title text-center" data-aos="fade-up">Instants Béninois 📸</h2>
        <div class="theme-filters" data-aos="fade-up">
          <button 
            v-for="theme in themes" 
            :key="theme" 
            :class="{ active: activeTheme === theme }" 
            @click="activeTheme = theme" 
            class="theme-btn"
          >
            {{ theme }}
          </button>
        </div>
        <div class="photo-masonry" data-aos="fade-up">
          <div v-for="(photo, i) in filteredPhotos" :key="i" class="masonry-item" @click="openModal(photo)">
            <img :src="photo.url" :alt="photo.theme" class="masonry-img">
            <div class="masonry-overlay">
              <span class="theme-tag">{{ photo.theme }}</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 5️⃣ Section Festivals et Événements 🎭 -->
    <section class="festivals-section py-16 px-4 md:px-8 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <h2 class="section-title text-center" data-aos="fade-up">Festivals Incontournables 🎭</h2>
        <p class="section-subtitle text-center mb-10" data-aos="fade-up">Vibrez au rythme des événements majeurs du pays.</p>
        <div class="festival-list">
          <div v-for="fest in festivals" :key="fest.name" class="festival-card glass-panel group" data-aos="fade-up">
            <div class="fest-date">
              <span class="fest-month">{{ fest.month }}</span>
              <span class="fest-day">{{ fest.day }}</span>
            </div>
            <div class="fest-info">
              <h3>{{ fest.name }}</h3>
              <p class="fest-location">📍 {{ fest.location }}</p>
              <p class="fest-desc">{{ fest.description }}</p>
            </div>
            <button class="btn-primary-sm group-hover:bg-opacity-80" @click="openModal(fest)">Détails</button>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section Final -->
    <section class="cta-section py-20 px-8" data-aos="fade-up">
      <div class="cta-card glass-panel text-center">
        <h2 class="hero-title" style="font-size: clamp(2rem, 4vw, 2.5rem); margin-bottom: 20px;">L'aventure commence ici</h2>
        <p class="hero-description" style="color: var(--miwa-text-muted); margin-bottom: 40px;">Prêt à explorer le Bénin ? Créez votre itinéraire sur-mesure grâce à notre IA.</p>
        <button @click="goToExperience" class="btn-premium">
          🚀 Lancer la création
        </button>
      </div>
    </section>

    <!-- 👉 MODAL DÉTAILS (Fiche détaillé) -->
    <transition name="fade">
      <div v-if="activeModal" class="miwa-modal" @click.self="closeModal">
        <div class="modal-content glass-premium">
          <button class="modal-close" @click="closeModal">×</button>
          
          <div class="modal-header">
            <img v-if="activeModal.image || activeModal.type === 'image'" :src="activeModal.image || activeModal.url" class="modal-img">
            <video v-else-if="activeModal.type === 'video'" :src="activeModal.url" class="modal-img" autoplay muted loop></video>
          </div>
          
          <div class="modal-body">
            <h2>{{ activeModal.title || activeModal.name }}</h2>
            <div v-if="activeModal.location" class="modal-meta">
              📍 {{ activeModal.location }}
            </div>
            <div class="modal-desc">
              <p v-if="activeModal.longDescription">{{ activeModal.longDescription }}</p>
              <p v-else>{{ activeModal.description || "Ce joyau caché est à découvrir lors de votre prochain voyage au Bénin. Notre IA peut l'intégrer à votre parcours idyllique." }}</p>
            </div>

            <!-- Ingrédients / Lieux (pour la nourriture par exp) -->
            <div v-if="activeModal.ingredients" class="modal-extra">
               <strong>🍽️ Ingrédients de base :</strong>
               <ul>
                 <li v-for="ing in activeModal.ingredients" :key="ing">✔️ {{ ing }}</li>
               </ul>
            </div>

            <div class="modal-footer mt-6">
              <button class="btn-magic w-full" @click="goToExperience">L'ajouter à mon Itinéraire ✨</button>
            </div>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();

// ========================
// 1️⃣ DÉFINITIONS DES DONNÉES
// ========================

// Galerie Principale
const mainGallery = [
  { type: 'image', url: new URL('../assets/img20.jpg', import.meta.url).href, title: 'La Porte du Non-Retour', location: 'Ouidah', description: "Monument commémoratif érigé en mémoire des esclaves déportés." },
  { type: 'video', url: new URL('../assets/video1.mp4', import.meta.url).href, title: 'Ganvié, la Venise d\'Afrique', location: 'Lac Nokoué', description: "Le plus grand village lacustre d'Afrique de l'Ouest." },
  { type: 'image', url: new URL('../assets/img24.jpg', import.meta.url).href, title: 'Les Palais d\'Abomey', location: 'Abomey', description: "L'ancienne capitale des Rois du Danhomè." },
  { type: 'image', url: new URL('../assets/img14.jpg', import.meta.url).href, title: 'Cotonou la Vibrante', location: 'Cotonou', description: "Capitale économique grouillante de vie et de marchés." },
  { type: 'image', url: new URL('../assets/img5.jpg', import.meta.url).href, title: 'Plages de Grand-Popo', location: 'Grand-Popo', description: "Détente sublime entre fleuve Mono et Océan Atlantique." },
  { type: 'image', url: new URL('../assets/img31.jpg', import.meta.url).href, title: 'Parc Pendjari', location: 'Nord-Bénin', description: "Une faune sauvage incroyable, réserve de l'UNSECO." },
];

// Plats Culinaires (Placeholders via img)
const foods = [
  { name: 'Amiwo (Pâte rouge)', image: new URL('../assets/img36.jpg', import.meta.url).href, description: 'Pâte de maïs cuisinée dans une sauce tomate avec poulet ou mouton.', ingredients: ['Farine de maïs', 'Tomates', 'Oignons', 'Volaille/Viande'], longDescription: 'Un classique dominical, cette pâte rouge savoureuse et délicatement parfumée épatera vos papilles.' },
  { name: 'Akassa', image: new URL('../assets/img37.jpg', import.meta.url).href, description: 'Pâte de maïs fermenté, souvent servie avec la sauce Moyo.', ingredients: ['Maïs fermenté', 'Feuilles de bananier', 'Sauce tomate/oignons fraîche'], longDescription: 'L\'Akassa, frais et léger, s\'accompagne parfaitement de poisson frit fraîchement péché ou de fromages marinés.' },
  { name: 'Ignames Pilées (Agbassan)', image: new URL('../assets/img38.jpg', import.meta.url).href, description: 'Plat signature du Centre et Nord Bénin avec sa sauce arachide.', ingredients: ['Igname', 'Sauce d\'arachide ou graine', 'Viande de brousse/bœuf'], longDescription: "C'est l'âme des collines: un plat lourd, délicieux et chaleureux qui rassemble les foules autour des sauces riches." }
];

// Instants Béninois (Galerie Thématique Masonry)
const themes = ['Tous', 'Paysages', 'Marchés', 'Architecture', 'Nature'];
const activeTheme = ref('Tous');

const allPhotos = [
  { url: new URL('../assets/img1.jpg', import.meta.url).href, theme: 'Nature', title: 'Verdure tropicale' },
  { url: new URL('../assets/img2.jpg', import.meta.url).href, theme: 'Paysages', title: 'Couché de Soleil' },
  { url: new URL('../assets/img8.jpg', import.meta.url).href, theme: 'Marchés', title: 'Étalage Dantokpa' },
  { url: new URL('../assets/img25.jpg', import.meta.url).href, theme: 'Architecture', title: 'Temple des Pythons' },
  { url: new URL('../assets/img33.jpg', import.meta.url).href, theme: 'Nature', title: 'Chutes de Kota' },
  { url: new URL('../assets/img12.jpg', import.meta.url).href, theme: 'Paysages', title: 'Vue Aérienne Route des Pêches' },
  { url: new URL('../assets/img18.jpg', import.meta.url).href, theme: 'Architecture', title: 'Place de l\'Amazone' },
  { url: new URL('../assets/img16.jpg', import.meta.url).href, theme: 'Marchés', title: 'Épices Ancestrales' }
];

const filteredPhotos = computed(() => {
  if (activeTheme.value === 'Tous') return allPhotos;
  return allPhotos.filter(p => p.theme === activeTheme.value);
});

// Festivals
const festivals = [
  { name: 'Festival Vodun', month: 'JAN', day: '10', location: 'Ouidah & Porto-Novo', description: 'La plus grande célébration officielle de la culture Vaudou au monde. Haut en couleur, chants, et ryhtmes trance.', longDescription: 'Chaque 10 Janvier, le Bénin vibre au rythme des tams-tams ancestraux. Les prêtres, les initiés et les curieux d\'outremer se réunissent sur la plage de Ouidah pour communier les esprits. Un instant touristique majestueux.' },
  { name: 'Gani', month: 'DEC', day: '15', location: 'Nikki', description: 'Fête traditionnelle équestre du puissant royaume de Nikki, dans le nord.', longDescription: 'Durant le Gani, l\'Empereur Bariba sort entouré de ses chevaux et cavaliers somptueusement parés. Un spectacle étourdissant de tambours royaux et de trompettes!' },
  { name: 'Festival International du Théâtre', month: 'MAR', day: '24', location: 'Cotonou', description: 'Le FITHEB regroupe les grands dramaturges et troupes d\'art d\'Afrique de l\'Ouest.', longDescription: 'Les quartiers prennent vie durant une semaine entière d\'arts, de théâtre, de danse urbaine et de cinéma indépendant à ciel ouvert.' }
];

// ========================
// 2️⃣ ÉTAT DE LA MODAL
// ========================
const activeModal = ref(null);

const openModal = (item) => {
  activeModal.value = item;
  document.body.style.overflow = 'hidden';
};

const closeModal = () => {
  activeModal.value = null;
  document.body.style.overflow = 'auto';
};

const goToExperience = () => {
  activeModal.value = null;
  document.body.style.overflow = 'auto';
  router.push('/experience');
};

onMounted(() => {
  AOS.init({ duration: 900, once: true });
});
</script>

<style scoped>
/* =========== GLOBAL =========== */
.destination-page {
  background-image: url('../assets/backgroundImg.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  padding-top: 80px;
  min-height: 100vh;
  position: relative;
  color: white;
}
.destination-page::before {
  content: '';
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(15, 15, 15, 0.85) 0%, rgba(5, 5, 5, 0.95) 100%);
  z-index: 0;
}
section { position: relative; z-index: 1; }

.section-title {
  font-size: clamp(2.2rem, 5vw, 3.2rem);
  font-weight: 700;
  margin-bottom: 16px;
  letter-spacing: -0.02em;
  background: linear-gradient(to right, #fff, rgba(255,255,255,0.7));
  background-clip: text;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.section-subtitle {
  font-size: 1.15rem;
  color: rgba(255, 255, 255, 0.6);
  margin-bottom: 40px;
  font-weight: 300;
  max-width: 600px;
  margin-inline: auto;
}

/* =========== 1️⃣ HERO =========== */
.destination-hero {
  padding: 120px 8% 80px;
  text-align: center;
  max-width: 1000px;
  margin: 0 auto;
}
.hero-uptitle {
  font-size: 0.85rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.35em;
  color: var(--miwa-rivera);
  margin-bottom: 24px;
}
.hero-title {
  font-size: clamp(3rem, 6vw, 5rem);
  font-weight: 800;
  line-height: 1.05;
  margin-bottom: 30px;
  letter-spacing: -0.03em;
}
.hero-description {
  font-size: 1.25rem;
  font-weight: 300;
  color: rgba(255, 255, 255, 0.7);
  line-height: 1.7;
  max-width: 800px;
  margin: 0 auto;
}

/* =========== GALERIE PRINCIPALE =========== */
.media-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 30px;
}
.media-card {
  position: relative;
  height: 380px; /* Taller for premium feel */
  border-radius: 24px;
  overflow: hidden;
  cursor: pointer;
  background: rgba(255,255,255,0.02);
  box-shadow: 0 10px 40px rgba(0,0,0,0.2);
  transform: translateZ(0); /* Hardware acceleration */
}
.media-visual {
  width: 100%; height: 100%; object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.media-card:hover .media-visual {
  transform: scale(1.05);
}
.overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0) 60%);
  display: flex; flex-direction: column;
  justify-content: flex-end;
  padding: 30px;
  opacity: 0.8;
  transition: opacity 0.5s ease;
}
.media-card:hover .overlay { opacity: 1; }
.overlay-title { font-size: 1.5rem; font-weight: 600; letter-spacing: -0.01em; }
.overlay-desc { font-size: 0.9rem; font-weight: 500; color: var(--miwa-rivera); margin-top: 8px; opacity: 0; transform: translateY(15px); transition: all 0.4s cubic-bezier(0.2, 0.8, 0.2, 1); }
.media-card:hover .overlay-desc { opacity: 1; transform: translateY(0); }

/* =========== 2️⃣ NOURRITURE =========== */
.food-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 40px;
}
.food-card {
  border-radius: 28px; overflow: hidden; padding: 0;
  display: flex; flex-direction: column;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.08);
  box-shadow: 0 20px 50px rgba(0,0,0,0.3);
  transition: all 0.4s ease;
}
.food-card:hover {
  transform: translateY(-8px);
  border-color: rgba(255,255,255,0.15);
  box-shadow: 0 30px 60px rgba(0,0,0,0.4);
}
.food-img-wrapper { height: 240px; overflow: hidden; }
.food-img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.7s ease; }
.food-card:hover .food-img { transform: scale(1.04); }
.food-content { padding: 30px; display: flex; flex-direction: column; flex: 1; }
.food-content h3 { font-size: 1.4rem; margin-bottom: 12px; font-weight: 600; letter-spacing: -0.01em;}
.food-content p { font-size: 1rem; color: rgba(255,255,255,0.6); margin-bottom: 25px; flex: 1; line-height: 1.6; font-weight: 300;}
.btn-text { background: none; border: none; color: white; font-weight: 500; font-size: 0.95rem; text-align: left; cursor: pointer; padding: 0; display: inline-flex; align-items: center; gap: 8px; transition: color 0.3s;}
.btn-text:hover { color: var(--miwa-rivera); }

/* =========== 3️⃣ CULTURE =========== */
.culture-layout {
  display: grid; grid-template-columns: 1fr 1fr; gap: 60px; align-items: center;
}
.culture-text p { font-size: 1.15rem; line-height: 1.8; color: rgba(255,255,255,0.7); margin-bottom: 30px; font-weight: 300;}
.culture-list { list-style: none; padding: 0; display: flex; flex-direction: column; gap: 20px; }
.culture-list li { 
  font-size: 1.1rem; 
  font-weight: 300;
  padding: 16px 20px; 
  border-radius: 16px; 
  background: linear-gradient(90deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0) 100%);
  border-left: 2px solid var(--miwa-rivera);
}
.culture-list li strong { font-weight: 600; color: white; }
.culture-media { position: relative; height: 100%; min-height: 500px; border-radius: 32px; overflow: hidden; box-shadow: 0 30px 60px rgba(0,0,0,0.5); }
.culture-video { width: 100%; height: 100%; object-fit: cover; }
.glass-float { position: absolute; bottom: 40px; right: -30px; background: rgba(20,20,20,0.6); backdrop-filter: blur(20px); padding: 20px 30px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.1); display: flex; flex-direction: column;}
.glass-float strong { font-weight: 600; font-size: 1.1rem; }
.glass-float span { font-weight: 300; font-size: 0.9rem; color: rgba(255,255,255,0.6); margin-top: 4px; }

/* =========== 4️⃣ PHOTOS THEMATIQUES =========== */
.theme-filters { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-bottom: 40px; }
.theme-btn { padding: 12px 28px; border-radius: 50px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); color: rgba(255,255,255,0.7); cursor: pointer; transition: all 0.3s ease; font-weight: 500; font-size: 0.95rem; backdrop-filter: blur(10px);}
.theme-btn:hover { background: rgba(255,255,255,0.1); color: white; }
.theme-btn.active { background: white; color: black; border-color: white; font-weight: 600; }

.photo-masonry {
  columns: 3 300px; column-gap: 30px;
}
.masonry-item {
  position: relative; break-inside: avoid; margin-bottom: 30px; border-radius: 20px; overflow: hidden; cursor: pointer;
  box-shadow: 0 15px 35px rgba(0,0,0,0.2);
  transform: translateZ(0);
}
.masonry-img { width: 100%; display: block; transition: transform 0.6s ease, filter 0.6s ease; }
.masonry-item:hover .masonry-img { transform: scale(1.03); filter: brightness(0.7); }
.masonry-overlay { position: absolute; inset: 0; padding: 25px; display: flex; align-items: flex-end; opacity: 0; transition: opacity 0.4s ease;}
.masonry-item:hover .masonry-overlay { opacity: 1; }
.theme-tag { background: rgba(0,0,0,0.6); backdrop-filter: blur(10px); color: white; border: 1px solid rgba(255,255,255,0.2); font-size: 0.75rem; font-weight: 600; padding: 6px 16px; border-radius: 50px; text-transform: uppercase; letter-spacing: 0.05em;}

/* =========== 5️⃣ FESTIVALS =========== */
.festival-list { display: flex; flex-direction: column; gap: 24px; max-width: 900px; margin: 0 auto;}
.festival-card { display: flex; align-items: center; padding: 30px; border-radius: 28px; gap: 30px; cursor: pointer; background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.05); transition: all 0.4s ease; box-shadow: 0 10px 30px rgba(0,0,0,0.15);}
.festival-card:hover { transform: translateY(-5px); background: rgba(255,255,255,0.04); border-color: rgba(255,255,255,0.12); box-shadow: 0 20px 40px rgba(0,0,0,0.25); }
.fest-date { display: flex; flex-direction: column; align-items: center; justify-content: center; background: rgba(255,255,255,0.05); padding: 20px 25px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.08); min-width: 110px;}
.fest-month { font-size: 0.85rem; font-weight: 600; color: var(--miwa-rivera); text-transform: uppercase; letter-spacing: 0.15em;}
.fest-day { font-size: 2.5rem; font-weight: 700; line-height: 1.1; margin-top: 5px;}
.fest-info { flex: 1; }
.fest-info h3 { font-size: 1.5rem; margin-bottom: 8px; font-weight: 600; letter-spacing: -0.01em;}
.fest-location { font-size: 0.9rem; color: rgba(255,255,255,0.5); margin-bottom: 12px; font-weight: 500;}
.fest-desc { font-size: 1.05rem; color: rgba(255,255,255,0.7); line-height: 1.6; font-weight: 300;}

/* =========== UI GENERALE & MODAL =========== */
.btn-premium { background: white; color: black; padding: 18px 45px; border-radius: 50px; font-weight: 600; font-size: 1.1rem; border: none; cursor: pointer; transition: all 0.4s ease; box-shadow: 0 10px 30px rgba(255,255,255,0.1); }
.btn-premium:hover { background: var(--miwa-rivera); color: white; transform: translateY(-2px); box-shadow: 0 15px 35px rgba(217, 131, 36, 0.3); }
.btn-outline { background: transparent; color: white; border: 1px solid rgba(255,255,255,0.4); padding: 14px 35px; border-radius: 50px; font-weight: 500; cursor: pointer; transition: all 0.4s ease;}
.btn-outline:hover { background: white; color: black; border-color: white;}
.btn-primary-sm { background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); padding: 12px 25px; border-radius: 50px; color: white; cursor: pointer; transition: all 0.3s ease; font-weight: 500; font-size: 0.95rem;}
.btn-primary-sm:hover { background: white; color: black; }
.btn-magic { background: white; color: black; padding: 18px; border-radius: 16px; font-weight: 600; border: none; cursor: pointer; font-size: 1.05rem; transition: all 0.3s;}
.btn-magic:hover { background: var(--miwa-rivera); color: white; }

/* Modal */
.miwa-modal {
  position: fixed; inset: 0; background: rgba(0,0,0,0.85); backdrop-filter: blur(8px); z-index: 100;
  display: flex; align-items: center; justify-content: center; padding: 20px;
}
.modal-content {
  width: 100%; max-width: 650px; border-radius: 32px; overflow: hidden; position: relative;
  background: #0a0a0a; border: 1px solid rgba(255,255,255,0.1); display: flex; flex-direction: column; max-height: 90vh;
  box-shadow: 0 40px 100px rgba(0,0,0,0.7);
}
.modal-header { height: 320px; width: 100%; background: #000; position: relative;}
.modal-header::after { content: ''; position: absolute; inset: 0; background: linear-gradient(to top, #0a0a0a 0%, transparent 40%); }
.modal-img { width: 100%; height: 100%; object-fit: cover; }
.modal-close { position: absolute; top: 20px; right: 20px; background: rgba(255,255,255,0.1); backdrop-filter: blur(10px); width: 40px; height: 40px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.2); color: white; font-size: 1.5rem; cursor: pointer; display: flex; align-items: center; justify-content: center; z-index: 2; transition: all 0.3s ease;}
.modal-close:hover { background: white; color: black; }
.modal-body { padding: 40px; overflow-y: auto; }
.modal-body h2 { font-size: 2rem; font-weight: 700; margin-bottom: 8px; letter-spacing: -0.01em;}
.modal-meta { font-size: 0.95rem; color: rgba(255,255,255,0.5); margin-bottom: 25px; font-weight: 500; text-transform: uppercase; letter-spacing: 0.1em;}
.modal-desc { font-size: 1.1rem; line-height: 1.7; color: rgba(255,255,255,0.8); margin-bottom: 30px; font-weight: 300;}
.modal-extra { background: rgba(255,255,255,0.03); padding: 25px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.05); margin-bottom: 30px;}
.modal-extra strong { font-size: 1.1rem; display: block; margin-bottom: 15px; font-weight: 600;}
.modal-extra ul { list-style: none; padding: 0; display: flex; flex-direction: column; gap: 12px;}
.modal-extra li { color: rgba(255,255,255,0.7); font-weight: 300; font-size: 1rem; display: flex; align-items: center; gap: 10px;}

.fade-enter-active, .fade-leave-active { transition: opacity 0.4s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }

/* Responsive Grid/Layouts */
@media (max-width: 900px) {
  .culture-layout { grid-template-columns: 1fr; gap: 40px; }
  .festival-card { flex-direction: column; text-align: center; padding: 25px;}
  .fest-date { width: 100%; }
  .glass-float { right: 20px; bottom: 20px; }
  .photo-masonry { columns: 2 200px; }
}
@media (max-width: 600px) {
  .photo-masonry { columns: 1 100%; }
  .hero-title { font-size: 2.5rem; }
  .section-title { font-size: 2rem; }
  .modal-body { padding: 25px; }
}
</style>
