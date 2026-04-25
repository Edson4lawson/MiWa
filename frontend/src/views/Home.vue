<template>

  <div class="home-page">

    <!-- Global Video Background -->

    <div class="global-bg">

      <video 

        autoplay 

        muted 

        loop 

        playsinline 

        class="bg-video"

      >

        <source src="../assets/homeBackgroundv.mp4" type="video/mp4">

      </video>

      <div class="global-overlay"></div>

    </div>



    <!-- Hero Section -->

    <section class="hero-section">



      <div class="hero-content">

        <div class="text-block" data-aos="fade-up">

          <p class="hero-uptitle">Voyage d'Exception</p>

          <h1 class="hero-title">Le Bénin n'est pas une destination.</h1>

          <p class="hero-subtitle">C'est une expérience à vivre.</p>

        </div>

      </div>



      <div class="scroll-indicator">

        <div class="mouse">

          <div class="wheel"></div>

        </div>

      </div>

    </section>



   

    <!-- Inspiration Section -->

    <section class="inspiration-section">

      <div class="section-container">

        <div class="inspiration-header" data-aos="fade-up">

          <h2 class="inspiration-title">Inspiration béninoise</h2>

          <p class="inspiration-subtitle">Le berceau du Vodun, des royaumes puissants et d’une nature préservée.</p>

          <span class="inspiration-small">Découvrez ce qui rend le Bénin unique au monde.</span>

        </div>

        

        <BeninGallery />



        <div class="inspiration-footer" data-aos="fade-up">

           <button @click="startFlow" class="btn-premium">

            <span>Decouvrez votre destination</span>

            <ArrowRight :size="20" class="icon-right" />

          </button>

        </div>

      </div>

    </section>

    

  </div>

</template>



<script setup>

import { onMounted } from 'vue';

import { useRouter } from 'vue-router';

import { ArrowRight, Sparkles } from 'lucide-vue-next';

// import GlobeFigma from '../components/GlobeFigma.vue';

import BeninGallery from '../components/BeninGallery.vue';

import AOS from 'aos';

import 'aos/dist/aos.css';



const router = useRouter();



const startFlow = () => {

  router.push('/destination');

};





// const goToDestination = () => {

//   router.push('/destination');

// };





onMounted(() => {

  AOS.init({

    duration: 1000,

    once: false

  });

});

</script>



<style scoped>

/* Global Background */

.global-bg {

  position: fixed;

  inset: 0;

  z-index: -1;

  width: 100vw;

  height: 100vh;

  overflow: hidden;

}



.bg-video {

  width: 100%;

  height: 100%;

  object-fit: cover;

}



.global-overlay {

  position: absolute;

  inset: 0;

  /* Overlay plus sombre pour faire ressortir les textes clairs */

  background: radial-gradient(circle at center, rgba(0, 0, 0, 0.2) 0%, rgba(0, 0, 0, 0.6) 100%);

}



/* Hero Section */

.hero-section {

  position: relative;

  height: 100vh;

  width: 100%;

  display: flex;

  align-items: center;

  overflow: hidden;

  padding: 0 8%;

  background: transparent; /* Transparent pour voir la vidéo globale */

}



.hero-content {

  position: relative;

  z-index: 10;

  width: 100%;

  max-width: 1400px;

  margin: 0 auto;

  display: flex;

  flex-direction: column;

  align-items: center;

  text-align: center;

}



.hero-uptitle {

  font-size: 0.85rem;

  font-weight: 700;

  text-transform: uppercase;

  letter-spacing: 0.3em;

  color: var(--miwa-rivera);

  margin-bottom: 20px;

}



.hero-title {

  font-size: clamp(2.5rem, 6vw, 4.8rem); /* Légèrement plus grand pour compenser le retrait du globe */

  line-height: 1.1;

  color: #FFFFFF; /* Blanc pour contraste sur fond vidéo sombre */

  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3); /* Ombre portée pour détacher le texte */

  margin-bottom: 24px;

  max-width: 900px;

}



.hero-subtitle {

  font-size: 1.5rem;

  color: rgba(255, 255, 255, 0.9); /* Blanc légèrement transparent */

  margin-bottom: 48px;

}



.btn-premium {

  display: inline-flex;

  align-items: center;

  gap: 12px;

}



.icon-right {

  transition: transform 0.3s;

}



.btn-premium:hover .icon-right {

  transform: translateX(5px);

}





/* Transition Section */

.transition-section {

  padding: 100px 8%;

  background-color: var(--miwa-quartz);

}



.transition-card {

  max-width: 900px;

  margin: 0 auto;

  padding: 80px 60px;

  text-align: center;

  display: flex;

  flex-direction: column;

  align-items: center;

  gap: 24px;

}



.icon-wrapper {

  width: 70px;

  height: 70px;

  background: var(--miwa-violet-subtle);

  border-radius: 20px;

  display: flex;

  align-items: center;

  justify-content: center;

  margin-bottom: 12px;

}



.transition-card h2 {

  font-size: 2.5rem;

}



.transition-card p {

  font-size: 1.15rem;

  color: var(--miwa-text-muted);

  max-width: 700px;

}



/* Inspiration Section */

.inspiration-section {

  padding: 120px 0;

  position: relative;

  background: transparent; /* Transparent pour voir la vidéo globale */

}



.section-container {

  position: relative;

  z-index: 2;

}



.inspiration-header {

  text-align: center;

  max-width: 800px;

  margin: 0 auto 80px;

  display: flex;

  flex-direction: column;

  gap: 24px;

}



.inspiration-title {

  font-family: 'Outfit', sans-serif;

  font-size: clamp(2.5rem, 4vw, 3.5rem);

  font-weight: 700;

  color: #FFFFFF;

  text-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);

  letter-spacing: -0.02em;

}



.inspiration-subtitle {

  font-size: 1.4rem;

  color: rgba(255, 255, 255, 0.85);

  font-weight: 400;

  line-height: 1.5;

}



.inspiration-footer {

  margin-top: 80px;

  display: flex;

  justify-content: center;

}



.scroll-indicator {

  position: absolute;

  bottom: 40px;

  left: 50%;

  transform: translateX(-50%);

  display: flex;

  justify-content: center;

}



.mouse {

  width: 26px;

  height: 44px;

  border: 2px solid var(--miwa-rivera);

  border-radius: 20px;

  display: flex;

  justify-content: center;

  padding-top: 8px;

}



.wheel {

  width: 4px;

  height: 8px;

  background-color: var(--miwa-rivera);

  border-radius: 2px;

  animation: scrollWheel 2s infinite;

}



@keyframes scrollWheel {

  0% { opacity: 1; transform: translateY(0); }

  100% { opacity: 0; transform: translateY(15px); }

}



@media (max-width: 1024px) {

  .hero-content { grid-template-columns: 1fr; text-align: center; }

  .globe-container { display: none; }

  .hero-title { margin: 0 auto 24px; }

  .btn-premium { margin: 0 auto; }

}

</style>

