<template>
  <div class="admin-login-page min-h-screen flex items-center justify-center relative overflow-hidden">
    <!-- Fond Immersif avec Vidéo ou Image -->
    <div class="bg-media">
      <div class="bg-overlay"></div>
      <img src="../assets/backgroundImg.jpg" alt="Benin Background" class="bg-image" />
    </div>

    <!-- Particules décoratives -->
    <div class="particles">
      <div v-for="i in 5" :key="i" :class="`particle p-${i}`"></div>
    </div>

    <!-- Carte de Connexion Premium -->
    <div class="login-container" data-aos="zoom-in" data-aos-duration="1200">
      <div class="login-card glass-premium">
        <!-- Section Logo -->
        <div class="logo-area">
          <div class="logo-wrapper">
            <img src="../assets/MiWa-icone.png" alt="MiWa Logo" class="admin-logo" />
            <div class="logo-glow"></div>
          </div>
          <h1 class="admin-title">MiWa Admin</h1>
          <p class="admin-subtitle">Panel de Gestion Privé — Benin Luxury</p>
        </div>

        <!-- Formulaire -->
        <form @submit.prevent="handleLogin" class="admin-form">
          <div class="form-grid">
            <!-- Email -->
            <div class="input-group">
              <label>Identifiant professionnel</label>
              <div class="input-field">
                <Mail class="icon" :size="20" />
                <input 
                  v-model="form.email" 
                  type="email" 
                  required 
                  placeholder="admin@miwa.com"
                  autocomplete="email"
                />
              </div>
            </div>

            <!-- Password -->
            <div class="input-group">
              <label>Code secret</label>
              <div class="input-field">
                <Lock class="icon" :size="20" />
                <input 
                  v-model="form.password" 
                  type="password" 
                  required 
                  placeholder="••••••••"
                  autocomplete="current-password"
                />
              </div>
            </div>
          </div>

          <!-- Options & Error -->
          <div class="form-options">
            <label class="checkbox-container">
              <input type="checkbox" v-model="rememberMe">
              <span class="checkmark"></span>
              Rester connecté
            </label>
            <a href="#" class="forgot-link">Accès perdu ?</a>
          </div>

          <!-- Error Alert -->
          <transition name="slide-fade">
            <div v-if="error" class="error-alert">
              <AlertCircle :size="18" />
              <span>{{ error }}</span>
            </div>
          </transition>

          <!-- Submit Button -->
          <button type="submit" class="btn-login" :disabled="loading">
            <div class="btn-content" v-if="!loading">
              <span>Se connecter</span>
              <ArrowRight class="btn-arrow" :size="18" />
            </div>
            <div v-else class="loader-container">
              <Loader2 class="spinning" :size="20" />
              <span>Authentification...</span>
            </div>
          </button>
        </form>

        <!-- Footer -->
        <div class="login-footer">
          <div class="divider"></div>
          <p>© 2024 MiWa — Benin Luxury Experience</p>
          <div class="legal-links">
            <span>Sécurité 256-bit ACTIVE</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { Mail, Lock, Loader2, AlertCircle, ArrowRight } from 'lucide-vue-next';
import AOS from 'aos';
import 'aos/dist/aos.css';

const router = useRouter();

const form = ref({
  email: '',
  password: ''
});

const rememberMe = ref(false);
const error = ref('');
const loading = ref(false);

const handleLogin = async () => {
  if (loading.value) return;
  
  loading.value = true;
  error.value = '';
  
  try {
    const response = await fetch('http://localhost:8003/api/auth/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify(form.value)
    });
    
    const data = await response.json();
    
    if (response.ok && data.success) {
       if (data.user.role === 'admin' || data.user.is_admin) {
         localStorage.setItem('admin_token', data.token);
         localStorage.setItem('admin_user', JSON.stringify(data.user));
         router.push('/admin/dashboard');
       } else {
         error.value = 'Accès refusé: Droits administrateurs requis.';
       }
    } else {
      error.value = data.message || 'Identifiants invalides.';
    }
  } catch (err) {
    error.value = 'Connexion au serveur backend impossible.';
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  AOS.init({
    duration: 1000,
    once: true
  });
});
</script>

<style scoped>
.admin-login-page {
  background: var(--miwa-text-dark);
  font-family: 'Inter', sans-serif;
}

/* Background & Media */
.bg-media {
  position: absolute;
  inset: 0;
  z-index: 0;
}

.bg-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: brightness(0.7) blur(2px);
  transform: scale(1.05);
}

.bg-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.9), rgba(45, 156, 219, 0.4));
  z-index: 1;
}

/* Login Card & Container */
.login-container {
  width: 100%;
  max-width: 480px;
  padding: 20px;
  z-index: 10;
}

.glass-premium {
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(30px) saturate(180%);
  -webkit-backdrop-filter: blur(30px) saturate(180%);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 40px;
  padding: 20px 40px;
  box-shadow: 0 40px 100px -20px rgba(0, 0, 0, 0.6);
  position: relative;
}

.glass-premium::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 40px;
  padding: 1.5px;
  background: linear-gradient(135deg, rgba(255,255,255,0.3) 0%, transparent 40%, rgba(16, 185, 129, 0.3) 100%);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}

/* Logo Area */
.logo-area {
  text-align: center;
  margin-bottom: 40px;
}

.logo-wrapper {
  position: relative;
  display: inline-block;
  margin-bottom: 20px;
}

.admin-logo {
  width: 100px;
  height: auto;
  position: relative;
  z-index: 2;
  filter: drop-shadow(0 0 15px rgba(255, 255, 255, 0.3));
}

.logo-glow {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 140%;
  height: 140%;
  background: radial-gradient(circle, rgba(45, 156, 219, 0.2) 0%, transparent 70%);
  z-index: 1;
}

.admin-title {
  font-family: 'Outfit', sans-serif;
  font-size: 2rem;
  font-weight: 800;
  color: white;
  margin-bottom: 6px;
  letter-spacing: -0.02em;
}

.admin-subtitle {
  font-size: 0.95rem;
  color: rgba(255, 255, 255, 0.6);
  font-weight: 500;
}

/* Form Styles */
.admin-form {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.input-group label {
  display: block;
  font-size: 0.85rem;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 10px;
  margin-left: 5px;
}

.input-field {
  position: relative;
  display: flex;
  align-items: center;
}

.input-field .icon {
  position: absolute;
  left: 18px;
  color: rgba(255, 255, 255, 0.4);
  transition: all 0.3s;
}

.input-field input {
  width: 100%;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 16px 16px 16px 52px;
  border-radius: 18px;
  color: white;
  font-size: 0.95rem;
  transition: all 0.3s ease;
}

.input-field input:focus {
  outline: none;
  background: rgba(255, 255, 255, 0.08);
  border-color: rgba(16, 185, 129, 0.5);
  box-shadow: 0 0 0 5px rgba(16, 185, 129, 0.1);
}

.input-field input:focus + .icon {
  color: var(--miwa-emerald);
}

/* Options */
.form-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.85rem;
  margin-bottom: 5px;
}

.forgot-link {
  color: rgba(255, 255, 255, 0.5);
  text-decoration: none;
  transition: color 0.3s;
}

.forgot-link:hover {
  color: var(--miwa-rivera);
}

/* Checkbox Custom */
.checkbox-container {
  display: flex;
  align-items: center;
  position: relative;
  padding-left: 28px;
  cursor: pointer;
  user-select: none;
  color: rgba(255, 255, 255, 0.7);
}

.checkbox-container input {
  position: absolute;
  opacity: 0;
  cursor: pointer;
  height: 0; width: 0;
}

.checkmark {
  position: absolute;
  top: 50%;
  left: 0;
  transform: translateY(-50%);
  height: 18px;
  width: 18px;
  background-color: rgba(255, 255, 255, 0.1);
  border-radius: 5px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s;
}

.checkbox-container:hover input ~ .checkmark {
  border-color: rgba(255, 255, 255, 0.4);
}

.checkbox-container input:checked ~ .checkmark {
  background-color: var(--miwa-emerald);
  border-color: var(--miwa-emerald);
}

.checkmark:after {
  content: "";
  position: absolute;
  display: none;
}

.checkbox-container input:checked ~ .checkmark:after {
  display: block;
}

.checkbox-container .checkmark:after {
  left: 6px;
  top: 2px;
  width: 5px;
  height: 9px;
  border: solid white;
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}

/* Button */
.btn-login {
  width: 100%;
  margin-top: 10px;
  padding: 18px;
  border-radius: 20px;
  border: none;
  background: linear-gradient(135deg, var(--miwa-rivera), var(--miwa-emerald));
  color: white;
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  box-shadow: 0 15px 30px rgba(16, 185, 129, 0.3);
}

.btn-login:hover:not(:disabled) {
  transform: translateY(-4px);
  box-shadow: 0 20px 40px rgba(16, 185, 129, 0.5);
}

.btn-login:active {
  transform: translateY(0);
}

.btn-login:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-content {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.loader-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.spinning {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* Error Alert */
.error-alert {
  background: rgba(239, 68, 68, 0.15);
  border: 1px solid rgba(239, 68, 68, 0.3);
  border-radius: 15px;
  padding: 12px 18px;
  color: #ff8a8a;
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.85rem;
  font-weight: 500;
}

/* Footer & Divider */
.login-footer {
  margin-top: 35px;
  text-align: center;
}

.divider {
  width: 100%;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
  margin-bottom: 25px;
}

.login-footer p {
  font-size: 0.8rem;
  color: rgba(255, 255, 255, 0.4);
}

.legal-links {
  margin-top: 15px;
  font-size: 0.7rem;
  color: var(--miwa-emerald);
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

/* Particles Animations */
.particles .particle {
  position: absolute;
  background: white;
  border-radius: 50%;
  filter: blur(1px);
  opacity: 0.15;
  z-index: 1;
}

.p-1 { width: 4px; height: 4px; top: 10%; left: 10%; animation: float 15s infinite; }
.p-2 { width: 8px; height: 8px; top: 70%; left: 80%; animation: float 25s infinite reverse; }
.p-3 { width: 3px; height: 3px; top: 40%; left: 20%; animation: float 20s infinite; }
.p-4 { width: 5px; height: 5px; top: 85%; left: 15%; animation: float 18s infinite reverse; }
.p-5 { width: 6px; height: 6px; top: 20%; left: 85%; animation: float 22s infinite; }

@keyframes float {
  0% { transform: translate(0, 0); }
  33% { transform: translate(30px, -50px); }
  66% { transform: translate(-20px, 40px); }
  100% { transform: translate(0, 0); }
}

/* Transitions */
.slide-fade-enter-active, .slide-fade-leave-active {
  transition: all 0.3s ease-out;
}

.slide-fade-enter-from, .slide-fade-leave-to {
  transform: translateY(-10px);
  opacity: 0;
}

/* Responsive Styles */
@media (max-width: 480px) {
  .login-card {
    padding: 40px 25px;
    border-radius: 30px;
  }
  
  .admin-title {
    font-size: 1.6rem;
  }
}
</style>
