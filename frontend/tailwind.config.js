export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'miwa-rivera': '#2D9CDB',
        'miwa-emerald': '#10B981',
        'miwa-dark': '#0F172A',
        'miwa-white': '#FFFFFF',
        'miwa-text-dark': '#0F172A',
        'miwa-text-rivera': '#2D9CDB',
        'miwa-text-muted': '#64748B',
        'miwa-glass-bg': 'rgba(255, 255, 255, 0.7)',
        'miwa-glass-border': 'rgba(255, 255, 255, 0.3)',
      },
      backdropBlur: { 
        'miwa': '10px',
      },
      borderRadius: {
        'xl': '32px',
        'lg': '20px',
      },
      boxShadow: {
        'miwa-glass': '0 8px 32px rgba(0, 0, 0, 0.08)',
      },
    },
  },
  plugins: [],
}
