<template>
  <div class="benin-gallery">
    <!-- BLOC 1: Grande gauche, 2 petites droites -->
    <div class="gallery-block block-1" data-aos="fade-up">
      <div class="media-container large-media clickable" @click="openLightbox('ganvie')">
        <img 
          src="../assets/image1.jpg" 
          alt="Ganvié" 
          class="gallery-img"
        />
        <div class="media-overlay">
          <div class="overlay-content">
            <span class="location-tag">Ganvié</span>
            <h4 class="media-title">La cité lacustre unique d’Afrique</h4>
          </div>
        </div>
      </div>
      <div class="side-stack">
        <div class="media-container small-media clickable" @click="openLightbox('ouidah')">
          <img 
            src="../assets/image2.jpg" 
            alt="Ouidah" 
            class="gallery-img"
          />
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Ouidah</span>
              <h4 class="media-title">Mémoire face à l’océan</h4>
            </div>
          </div>
        </div>
        <div class="media-container small-media clickable" @click="openLightbox('abomey')">
          <img 
            src="../assets/image3.jpg" 
            alt="Abomey" 
            class="gallery-img"
          />
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Abomey</span>
              <h4 class="media-title">Héritage du royaume du Dahomey</h4>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- BLOC 2: 2 petites gauches, Grande droite (Inversé) -->
    <div class="gallery-block block-2" data-aos="fade-up" data-aos-delay="200">
      <div class="side-stack">
        <div class="media-container small-media clickable" @click="openLightbox('cotonou')">
          <img 
            src="../assets/image4.jpg" 
            alt="Cotonou" 
            class="gallery-img"
          />
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Cotonou</span>
              <h4 class="media-title">L'effervescence du Bénin</h4>
            </div>
          </div>
        </div>
        <div class="media-container small-media clickable" @click="openLightbox('porto-novo')">
          <img 
            src="../assets/image5.jpg" 
            alt="Porto-Novo" 
            class="gallery-img top-aligned"
          />
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Porto-Novo</span>
              <h4 class="media-title">Architecture coloniale et jardins</h4>
            </div>
          </div>
        </div>
      </div>
      <div class="media-container large-media clickable" @click="openLightbox('pendjari')">
        <img 
          src="../assets/image6.jpg" 
          alt="Pendjari" 
          class="gallery-img"
        />
        <div class="media-overlay">
          <div class="overlay-content">
            <span class="location-tag">Parc de la Pendjari</span>
            <h4 class="media-title">Sanctuaire sauvage d'Afrique de l'Ouest</h4>
          </div>
        </div>
      </div>
    </div>

    <!-- BLOC 3: Vidéo + 2 images (Alignés) -->
    <div class="gallery-block block-3" data-aos="fade-up" data-aos-delay="400">
      <div class="media-container video-media clickable" @click="openLightbox('dantokpa')">
        <img 
          src="../assets/image8.jpg" 
          alt="Dantokpa" 
          class="gallery-img"
        />
        <div class="media-overlay always-visible">
          <div class="overlay-content">
            <span class="location-tag">Dantokpa</span>
            <h4 class="media-title">Marché mythique</h4>
          </div>
        </div>
      </div>
      <div class="horizontal-flex">
        <div class="media-container small-media clickable" @click="openLightbox('natitingou')">
          <img 
            src="../assets/image7.jpg" 
            alt="Natitingou" 
            class="gallery-img"
          />
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Atacora</span>
              <h4 class="media-title">Montagnes sacrées</h4>
            </div>
          </div>
        </div>
        <div class="media-container small-media">
          <video 
            autoplay 
            muted 
            loop 
            playsinline
            class="gallery-video"
            poster="../assets/image1.jpg"
          >
            <source src="../assets/video1.mp4" type="video/mp4">
          </video>
          <div class="media-overlay">
            <div class="overlay-content">
              <span class="location-tag">Grand-Popo</span>
              <h4 class="media-title">Sérénité côtière</h4>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// Simplifié pour se concentrer sur le layout demandé. 
// On peut rajouter la lightbox après si vraiment nécessaire, 
// mais ici on respecte surtout la structure visuelle.
const openLightbox = (id) => {
  console.log('Opening lightbox for:', id);
};
</script>

<style scoped>
.benin-gallery {
  display: flex;
  flex-direction: column;
  gap: 32px;
  padding: 0 8%;
  max-width: 1400px;
  margin: 0 auto;
}

.gallery-block {
  display: flex;
  gap: 24px;
  height: 600px; /* Taille légèrement plus contenue pour un look plus équilibré */
}

.clickable {
  cursor: pointer;
}

/* Base media container styles */
.media-container {
  position: relative;
  border-radius: 12px; /* Coins légèrement arrondis comme demandé */
  overflow: hidden;
  background-color: #f5f5f5;
  transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
}

.gallery-img, .gallery-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.8s cubic-bezier(0.23, 1, 0.32, 1);
}

.top-aligned {
  object-position: top; /* Ajusté pour voir le haut de l'image */
}

.media-container:hover .gallery-img {
  transform: scale(1.08); /* Zoom léger comme demandé */
}

/* Layout widths */
.large-media {
  flex: 0 0 65%; /* Valeur par défaut */
}

/* Application des réductions spécifiques demandées (-10% longueur, -20% largeur) */
.block-1 .large-media, 
.block-2 .large-media {
  flex: 0 0 52%; /* 65% réduit de 20% = 52% */
  height: 540px; /* 600px réduit de 10% = 540px */
  align-self: center; /* Centrage vertical pour l'élégance */
}

.gallery-block {
  display: flex;
  gap: 24px;
  height: 600px;
  justify-content: center; /* Centre le contenu pour gérer l'espace supplémentaire */
}

.block-3 {
  height: 300px; /* Réduit de moitié par rapport aux 600px par défaut */
}

.side-stack {
  flex: 0 0 35%; /* Garde la largeur originale pour les piles d'images */
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.video-media {
  flex: 0 0 50%; /* Adjusted for a 3-way horizontal split feel */
}

.horizontal-flex {
  flex: 0 0 50%;
  display: flex;
  gap: 24px;
}

.horizontal-flex .small-media {
  flex: 1;
}

/* Hover Effects and Overlays */
.media-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.6) 0%, transparent 60%);
  display: flex;
  align-items: flex-end;
  padding: 32px;
  opacity: 0; /* Caché par défaut comme demandé */
  transition: opacity 0.4s ease;
}

.media-container:hover .media-overlay {
  opacity: 1;
}

.media-overlay.always-visible {
  opacity: 1;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.4) 0%, transparent 40%);
}

.overlay-content {
  transform: translateY(20px);
  transition: transform 0.4s ease;
}

.media-container:hover .overlay-content {
  transform: translateY(0);
}

.location-tag {
  color: var(--miwa-rivera-light);
  font-size: 0.8rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  margin-bottom: 8px;
  display: block;
}

.media-title {
  color: white;
  font-size: 1.4rem;
  font-weight: 600;
  line-height: 1.3;
}

/* Responsive */
@media (max-width: 1024px) {
  .gallery-block {
    flex-direction: column;
    height: auto;
  }
  
  .large-media, .side-stack, .video-media, .horizontal-flex {
    flex: none;
    width: 100%;
  }
  
  .block-2 .side-stack {
    order: 2;
  }
  
  .media-container {
    height: 350px;
  }
  
  .large-media {
    height: 450px;
  }
  
  .horizontal-flex {
    flex-direction: column;
  }
}

@media (max-width: 768px) {
  .benin-gallery {
    padding: 0 5%;
    gap: 16px;
  }
  
  .gallery-block {
    gap: 16px;
  }
  
  .side-stack, .flex-images {
    gap: 16px;
  }
}
</style>
