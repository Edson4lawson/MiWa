<template>
  <div class="apropos-page">
    <!-- Hero Section -->
    <section class="hero-section" data-aos="fade-up">
      <div class="hero-content">
        <p class="hero-uptitle">Qui sommes-nous</p>
        <h1 class="hero-title">MiWa, l'art du voyage d'exception</h1>
        <p class="hero-description">
          Nous ne créons pas des voyages, nous orchestrons des expériences qui vous transforment. 
          MiWa est né d'une passion pour le Bénin et d'une vision : révéler les trésors cachés 
          d'une destination que le monde connaît encore mal.
        </p>
      </div>
    </section>

    <!-- Mission Section -->
    <section class="mission-section">
      <div class="mission-grid">
        <div class="mission-card glass" data-aos="fade-right">
          <div class="card-icon">
            <Heart :size="32" color="var(--miwa-rivera)" />
          </div>
          <h3>Notre Mission</h3>
          <p>
            Offrir des voyages sur mesure qui transcendent le tourisme classique. 
            Chaque itinéraire est une invitation à découvrir l'âme du Bénin, 
            entre authenticité, luxe discret et rencontres humaines.
          </p>
        </div>

        <div class="mission-card glass" data-aos="fade-up" data-aos-delay="100">
          <div class="card-icon">
            <Target :size="32" color="var(--miwa-violet)" />
          </div>
          <h3>Notre Vision</h3>
          <p>
            Devenir la référence mondiale pour les voyages d'exception en Afrique de l'Ouest, 
            en alliant intelligence artificielle et expertise humaine pour composer 
            des expériences uniques et mémorables.
          </p>
        </div>

        <div class="mission-card glass" data-aos="fade-left" data-aos-delay="200">
          <div class="card-icon">
            <Shield :size="32" color="var(--miwa-rivera)" />
          </div>
          <h3>Nos Valeurs</h3>
          <p>
            Excellence, authenticité, respect des cultures locales et durabilité. 
            Chaque voyage MiWa soutient l'économie locale et préserve 
            le patrimoine culturel béninois pour les générations futures.
          </p>
        </div>
      </div>
    </section>

    <!-- Équipe Section -->
    <section class="team-section" data-aos="fade-up">
      <h2 class="section-title">L'équipe MiWa</h2>
      <p class="section-subtitle">
        Des experts passionnés au service de votre évasion
      </p>

      <div class="team-grid">
        <div class="team-card glass" data-aos="zoom-in" data-aos-delay="0">
          <div class="team-avatar">
            <User :size="40" />
          </div>
          <h4>Sophia Johnson</h4>
          <p class="team-role">Fondatrice & CEO</p>
          <p class="team-bio">
            15 ans d'expérience dans le voyage de luxe. Passionnée par l'Afrique de l'Ouest.
          </p>
        </div>

        <div class="team-card glass" data-aos="zoom-in" data-aos-delay="100">
          <div class="team-avatar">
            <User :size="40" />
          </div>
          <h4>Théodore Agossou</h4>
          <p class="team-role">Expert Local</p>
          <p class="team-bio">
            Béninois d'origine, guide culturel et ambassadeur de notre destination.
          </p>
        </div>

        <div class="team-card glass" data-aos="zoom-in" data-aos-delay="200">
          <div class="team-avatar">
            <User :size="40" />
          </div>
          <h4>Marie Dubois</h4>
          <p class="team-role">Directrice IA</p>
          <p class="team-bio">
            Architecte de notre moteur d'intelligence artificielle pour itinéraires personnalisés.
          </p>
        </div>

        <div class="team-card glass" data-aos="zoom-in" data-aos-delay="300">
          <div class="team-avatar">
            <User :size="40" />
          </div>
          <h4>Julien Martin</h4>
          <p class="team-role">Concierge Chef</p>
          <p class="team-bio">
            Expert en services premium et expériences VIP, disponible 24/7.
          </p>
        </div>
      </div>
    </section>

    <!-- Crédibilité / Partenaires -->
    <section class="credibility-section">
      <div class="credibility-content" data-aos="fade-up">
        <h2>Ils nous font confiance</h2>
        <p>
          MiWa collabore avec les meilleurs établissements et partenaires du Bénin 
          pour garantir une expérience irréprochable.
        </p>

        <div class="partners-grid">
          <div class="partner-logo glass" v-for="i in 5" :key="i" data-aos="fade-in" :data-aos-delay="i * 50">
            <Building2 :size="40" color="var(--miwa-text-muted)" />
            <span>Partenaire {{ i }}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Témoignages -->
    <section class="testimonials-section" data-aos="fade-up">
      <h2 class="section-title">Ce que disent nos voyageurs</h2>
      
      <div class="testimonials-grid">
        <div class="testimonial-card glass" data-aos="fade-right">
          <div class="quote-icon">
            <Quote :size="32" />
          </div>
          <p class="testimonial-text">
            "MiWa a transformé ma vision du Bénin. Chaque journée était une découverte, 
            chaque rencontre un privilège. Une expérience inoubliable !"
          </p>
          <div class="testimonial-author">
            <div class="author-avatar">
              <User :size="20" />
            </div>
            <div>
              <p class="author-name">Claire Fontaine</p>
              <p class="author-location">Paris, France</p>
            </div>
          </div>
        </div>

        <div class="testimonial-card glass" data-aos="fade-up" data-aos-delay="100">
          <div class="quote-icon">
            <Quote :size="32" />
          </div>
          <p class="testimonial-text">
            "Un service impeccable, une attention aux détails remarquable. 
            L'IA a su composer un itinéraire qui correspondait exactement à nos attentes."
          </p>
          <div class="testimonial-author">
            <div class="author-avatar">
              <User :size="20" />
            </div>
            <div>
              <p class="author-name">James Anderson</p>
              <p class="author-location">New York, USA</p>
            </div>
          </div>
        </div>

        <div class="testimonial-card glass" data-aos="fade-left" data-aos-delay="200">
          <div class="quote-icon">
            <Quote :size="32" />
          </div>
          <p class="testimonial-text">
            "Authenticité et luxe parfaitement dosés. MiWa nous a permis de vivre 
            le Bénin comme des privilégiés tout en respectant la culture locale."
          </p>
          <div class="testimonial-author">
            <div class="author-avatar">
              <User :size="20" />
            </div>
            <div>
              <p class="author-name">Sophie Laurent</p>
              <p class="author-location">Genève, Suisse</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Final -->
    <section class="cta-section" data-aos="fade-up">
      <div class="cta-card glass">
        <p>Alors etes-vous pret a effectuer le voyage de vos rêves au Bénin ?</p>
        <div class="cta-buttons">
          <button @click="goToExperience" class="btn-premium">
            <span>Planifier mon séjour</span>
            <ArrowRight :size="20" />
          </button>
          <button @click="goToHome" class="btn-secondary">
            <span>Retour à l'accueil</span>
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { 
  Heart, Target, Shield, User, Building2, Quote, 
  Sparkles, ArrowRight 
} from 'lucide-vue-next';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();

const goToExperience = () => {
  router.push('/experience');
};

const goToHome = () => {
  router.push('/');
};

onMounted(() => {
  AOS.init({
    duration: 1000,
    once: false
  });
});
</script>

<style scoped>
.apropos-page {
  background-image: url('../assets/aProposImg.jpg');
  background-size: cover;
  background-position: top center; /* Ajusté pour voir le haut de l'image */
  background-attachment: fixed;
  padding-top: 80px;
  position: relative;
  min-height: 100vh;
}

/* Overlay global pour la lisibilité */
.apropos-page::before {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  z-index: 0;
}

/* On s'assure que le contenu est au-dessus de l'overlay */
.hero-section, .mission-section, .team-section, .credibility-section, .testimonials-section, .cta-section {
  position: relative;
  z-index: 1;
}

/* Hero Section */
.hero-section {
  padding: 120px 8% 80px;
  text-align: center;
  max-width: 1000px;
  margin: 0 auto;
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
  font-size: clamp(2.5rem, 5vw, 4rem);
  line-height: 1.2;
  color: #FFFFFF;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  margin-bottom: 32px;
}

.hero-description {
  font-size: 1.2rem;
  line-height: 1.8;
  color: rgba(255, 255, 255, 0.9);
  max-width: 900px;
  margin: 0 auto;
}

/* Mission Section */
.mission-section {
  padding: 80px 8%;
  background: transparent;
}

.mission-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
  max-width: 1200px;
  margin: 0 auto;
}

.mission-card {
  padding: 50px 40px;
  text-align: center;
  transition: transform 0.3s ease;
}

.mission-card:hover {
  transform: translateY(-10px);
}

.card-icon {
  width: 80px;
  height: 80px;
  background: var(--miwa-violet-subtle);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 24px;
}

.mission-card h3 {
  font-size: 1.8rem;
  margin-bottom: 16px;
  color: #FFFFFF;
}

.mission-card p {
  font-size: 1.05rem;
  line-height: 1.7;
  color: rgba(255, 255, 255, 0.85);
}

/* Team Section */
.team-section {
  padding: 100px 8%;
}

.section-title {
  text-align: center;
  font-size: 3rem;
  margin-bottom: 16px;
  color: #FFFFFF;
  text-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.section-subtitle {
  text-align: center;
  font-size: 1.2rem;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 60px;
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
  max-width: 1200px;
  margin: 0 auto;
}

.team-card {
  padding: 40px 30px;
  text-align: center;
  transition: transform 0.3s ease;
}

.team-card:hover {
  transform: scale(1.05);
}

.team-avatar {
  width: 100px;
  height: 100px;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-violet));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 20px;
  color: white;
}

.team-card h4 {
  font-size: 1.4rem;
  margin-bottom: 8px;
  color: var(--miwa-text-dark);
}

.team-role {
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--miwa-rivera);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 12px;
}

.team-bio {
  font-size: 0.95rem;
  line-height: 1.6;
  color: var(--miwa-text-muted);
}

/* Credibility Section */
.credibility-section {
  padding: 100px 8%;
  background: transparent;
}

.credibility-content {
  max-width: 1200px;
  margin: 0 auto;
  text-align: center;
}

.credibility-content h2 {
  font-size: 2.5rem;
  margin-bottom: 16px;
  color: #FFFFFF;
}

.credibility-content > p {
  font-size: 1.1rem;
  color: rgba(255, 255, 255, 0.85);
  margin-bottom: 60px;
  max-width: 700px;
  margin-left: auto;
  margin-right: auto;
}

.partners-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 25px;
}

.partner-logo {
  padding: 40px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  transition: transform 0.3s ease;
}

.partner-logo:hover {
  transform: scale(1.05);
}

.partner-logo span {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--miwa-text-muted);
}

/* Testimonials Section */
.testimonials-section {
  padding: 100px 8%;
}

.testimonials-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
  max-width: 1200px;
  margin: 0 auto;
}

.testimonial-card {
  padding: 40px;
  position: relative;
}

.quote-icon {
  color: var(--miwa-rivera);
  opacity: 0.2;
  margin-bottom: 20px;
}

.testimonial-text {
  font-size: 1.05rem;
  line-height: 1.7;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 30px;
  font-style: italic;
}

.testimonial-author {
  display: flex;
  align-items: center;
  gap: 15px;
}

.author-avatar {
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-violet));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
}

.author-name {
  font-size: 1rem;
  font-weight: 700;
  color: #FFFFFF;
  margin-bottom: 4px;
}

.author-location {
  font-size: 0.85rem;
  color: rgba(255, 255, 255, 0.7);
}

/* CTA Section */
.cta-section {
  padding: 100px 8%;
  background: linear-gradient(135deg, rgba(107, 144, 128, 0.1) 0%, rgba(155, 126, 189, 0.1) 100%);
}

.cta-card {
  max-width: 700px;
  margin: 0 auto;
  padding: 80px 60px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

.cta-card h2 {
  font-size: 2.5rem;
  color: var(--miwa-text-dark);
}

.cta-card p {
  font-size: 1.15rem;
  color: var(--miwa-text-muted);
  margin-bottom: 20px;
}

.cta-buttons {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  justify-content: center;
}

.btn-premium,
.btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 18px 40px;
  border-radius: 50px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  border: none;
}

.btn-secondary {
  background: white;
  color: var(--miwa-rivera);
  border: 2px solid var(--miwa-rivera);
}

.btn-secondary:hover {
  background: var(--miwa-rivera);
  color: white;
  transform: scale(1.05) translateY(-3px);
}

/* Responsive */
@media (max-width: 768px) {
  .hero-section {
    padding: 80px 5% 60px;
  }

  .mission-grid,
  .team-grid,
  .testimonials-grid {
    grid-template-columns: 1fr;
  }

  .cta-card {
    padding: 60px 30px;
  }

  .cta-buttons {
    flex-direction: column;
    width: 100%;
  }

  .btn-premium,
  .btn-secondary {
    width: 100%;
    justify-content: center;
  }
}
</style>
